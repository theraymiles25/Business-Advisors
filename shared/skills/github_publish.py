"""GitHub Publish Skill - Pushes final reports to a GitHub repository.

Uses PyGithub to upload PDF and Markdown report files to the client's
folder in the configured GitHub repository. Supports creating new files,
updating existing ones, and organizing reports by client and date.
"""

from __future__ import annotations

import base64
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

from config.settings import GITHUB_TOKEN, GITHUB_REPO

logger = logging.getLogger(__name__)


class GitHubPublishError(Exception):
    """Raised when a GitHub publish operation fails."""


class GitHubPublishSkill:
    """Publishes report files (PDF and Markdown) to a GitHub repository.

    Organizes files under a client-specific folder structure in the
    configured repository. Handles both creating new files and updating
    existing ones.

    Expected repo structure:
        clients/
            {client_name}/
                reports/
                    {agent_name}.md
                    {agent_name}.pdf
                    consolidated_report.md
                    consolidated_report.pdf
    """

    def __init__(
        self,
        github_token: Optional[str] = None,
        github_repo: Optional[str] = None,
        branch: str = "main",
    ):
        """Initialize the GitHub publisher.

        Args:
            github_token: GitHub personal access token. Falls back to config.
            github_repo: Repository in 'owner/repo' format. Falls back to config.
            branch: Branch to push to. Defaults to 'main'.
        """
        self._token = github_token or GITHUB_TOKEN
        self._repo_name = github_repo or GITHUB_REPO
        self._branch = branch
        self._github = None
        self._repo = None

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self) -> str:
        """Return a prompt describing the GitHub publish workflow.

        Returns:
            A prompt string.
        """
        return (
            "After generating the final reports, publish them to the GitHub repository.\n\n"
            "The publish process:\n"
            "1. Upload the Markdown report to clients/{client_name}/reports/{report_name}.md\n"
            "2. Upload the PDF report to clients/{client_name}/reports/{report_name}.pdf\n"
            "3. Update the client's index/README if one exists\n"
            "4. Commit with a descriptive message including the date and agent name\n\n"
            "Confirm the repository path and branch before publishing."
        )

    def format_context(self, client_name: str, files: list[Path]) -> str:
        """Format publish context for logging or confirmation.

        Args:
            client_name: The client folder name.
            files: List of file paths to publish.

        Returns:
            A context string.
        """
        lines = [
            "GITHUB PUBLISH PLAN:",
            f"  Repository: {self._repo_name}",
            f"  Branch: {self._branch}",
            f"  Client Folder: clients/{client_name}/reports/",
            f"  Files to publish: {len(files)}",
        ]
        for f in files:
            lines.append(f"    - {f.name} ({self._format_file_size(f)})")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Connection management
    # ------------------------------------------------------------------

    def _get_repo(self):
        """Lazy-initialize the GitHub connection and repository object.

        Returns:
            A PyGithub Repository object.

        Raises:
            GitHubPublishError: If connection or auth fails.
        """
        if self._repo is not None:
            return self._repo

        if not self._token:
            raise GitHubPublishError(
                "GitHub token not configured. Set GITHUB_TOKEN in environment or .env file."
            )
        if not self._repo_name:
            raise GitHubPublishError(
                "GitHub repository not configured. Set GITHUB_REPO in environment or .env file."
            )

        try:
            from github import Github, GithubException
        except ImportError as exc:
            raise GitHubPublishError(
                "PyGithub is required for GitHub publishing. "
                "Install it with: pip install PyGithub"
            ) from exc

        try:
            self._github = Github(self._token)
            self._repo = self._github.get_repo(self._repo_name)
            logger.info("Connected to GitHub repo: %s", self._repo_name)
            return self._repo
        except Exception as exc:
            raise GitHubPublishError(
                f"Failed to connect to GitHub repository '{self._repo_name}': {exc}"
            ) from exc

    # ------------------------------------------------------------------
    # Publish operations
    # ------------------------------------------------------------------

    def publish_file(
        self,
        file_path: Path,
        client_name: str,
        subfolder: str = "reports",
        commit_message: Optional[str] = None,
    ) -> str:
        """Publish a single file to the client's folder in the repo.

        Creates the file if it does not exist, or updates it if it does.

        Args:
            file_path: Local path to the file to publish.
            client_name: Client folder name in the repository.
            subfolder: Subfolder under the client directory. Defaults to 'reports'.
            commit_message: Custom commit message. Auto-generated if not provided.

        Returns:
            The URL of the file in the repository.

        Raises:
            GitHubPublishError: If the file cannot be read or the publish fails.
            FileNotFoundError: If the local file does not exist.
        """
        from github import GithubException

        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        repo = self._get_repo()
        repo_path = f"clients/{self._sanitize_name(client_name)}/{subfolder}/{file_path.name}"

        # Read file content
        content = file_path.read_bytes()
        is_binary = file_path.suffix.lower() in (".pdf", ".png", ".jpg", ".jpeg", ".gif")

        if commit_message is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            commit_message = (
                f"Update {file_path.name} for {client_name} ({timestamp})"
            )

        try:
            # Check if file already exists
            existing = repo.get_contents(repo_path, ref=self._branch)
            if is_binary:
                encoded = base64.b64encode(content).decode("utf-8")
                repo.update_file(
                    repo_path, commit_message, encoded, existing.sha,
                    branch=self._branch,
                )
            else:
                repo.update_file(
                    repo_path, commit_message,
                    content.decode("utf-8"), existing.sha,
                    branch=self._branch,
                )
            logger.info("Updated %s in repo", repo_path)
        except GithubException as exc:
            if exc.status == 404:
                # File does not exist, create it
                if is_binary:
                    encoded = base64.b64encode(content).decode("utf-8")
                    repo.create_file(
                        repo_path, commit_message, encoded,
                        branch=self._branch,
                    )
                else:
                    repo.create_file(
                        repo_path, commit_message,
                        content.decode("utf-8"),
                        branch=self._branch,
                    )
                logger.info("Created %s in repo", repo_path)
            else:
                raise GitHubPublishError(
                    f"Failed to publish {file_path.name}: {exc}"
                ) from exc

        return f"https://github.com/{self._repo_name}/blob/{self._branch}/{repo_path}"

    def publish_reports(
        self,
        client_name: str,
        report_files: list[Path],
        commit_message: Optional[str] = None,
    ) -> list[str]:
        """Publish multiple report files for a client.

        Args:
            client_name: Client folder name.
            report_files: List of local file paths to publish.
            commit_message: Custom commit message (shared for all files).

        Returns:
            List of URLs for the published files.

        Raises:
            GitHubPublishError: If any publish operation fails.
        """
        urls: list[str] = []
        errors: list[str] = []

        for file_path in report_files:
            try:
                url = self.publish_file(
                    file_path, client_name,
                    commit_message=commit_message,
                )
                urls.append(url)
            except Exception as exc:
                error_msg = f"Failed to publish {file_path.name}: {exc}"
                logger.error(error_msg)
                errors.append(error_msg)

        if errors:
            logger.warning(
                "Published %d/%d files. Errors: %s",
                len(urls), len(report_files), "; ".join(errors),
            )

        return urls

    def publish_client_reports(
        self,
        client_name: str,
        reports_dir: Path,
    ) -> list[str]:
        """Publish all reports from a client's local reports directory.

        Scans the directory for .md and .pdf files and publishes them all.

        Args:
            client_name: Client folder name.
            reports_dir: Local directory containing the report files.

        Returns:
            List of URLs for the published files.

        Raises:
            FileNotFoundError: If the reports directory does not exist.
        """
        reports_dir = Path(reports_dir)
        if not reports_dir.exists():
            raise FileNotFoundError(f"Reports directory not found: {reports_dir}")

        files = sorted(
            p for p in reports_dir.iterdir()
            if p.suffix.lower() in (".md", ".pdf")
        )

        if not files:
            logger.warning("No .md or .pdf files found in %s", reports_dir)
            return []

        timestamp = datetime.now().strftime("%Y-%m-%d")
        commit_msg = f"Publish reports for {client_name} ({timestamp})"
        return self.publish_reports(client_name, files, commit_message=commit_msg)

    # ------------------------------------------------------------------
    # Repository inspection
    # ------------------------------------------------------------------

    def list_client_files(self, client_name: str) -> list[str]:
        """List all files in a client's reports folder in the repo.

        Args:
            client_name: Client folder name.

        Returns:
            List of file paths in the repository.
        """
        from github import GithubException

        repo = self._get_repo()
        repo_path = f"clients/{self._sanitize_name(client_name)}/reports"

        try:
            contents = repo.get_contents(repo_path, ref=self._branch)
            if isinstance(contents, list):
                return [c.path for c in contents]
            return [contents.path]
        except GithubException as exc:
            if exc.status == 404:
                return []
            raise GitHubPublishError(
                f"Failed to list files for {client_name}: {exc}"
            ) from exc

    def client_folder_exists(self, client_name: str) -> bool:
        """Check if a client folder exists in the repository.

        Args:
            client_name: Client folder name.

        Returns:
            True if the folder exists.
        """
        from github import GithubException

        repo = self._get_repo()
        try:
            repo.get_contents(
                f"clients/{self._sanitize_name(client_name)}",
                ref=self._branch,
            )
            return True
        except GithubException:
            return False

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _sanitize_name(name: str) -> str:
        """Sanitize a client name for use as a directory name.

        Replaces spaces and special characters with underscores.

        Args:
            name: The raw client name.

        Returns:
            A filesystem-safe name.
        """
        safe = name.strip().lower()
        safe = safe.replace(" ", "_")
        safe = "".join(c for c in safe if c.isalnum() or c in ("_", "-"))
        return safe or "unnamed_client"

    @staticmethod
    def _format_file_size(path: Path) -> str:
        """Format a file's size for display.

        Args:
            path: Path to the file.

        Returns:
            Human-readable file size string.
        """
        if not path.exists():
            return "unknown"
        size = path.stat().st_size
        if size < 1024:
            return f"{size} B"
        if size < 1024 * 1024:
            return f"{size / 1024:.1f} KB"
        return f"{size / (1024 * 1024):.1f} MB"
