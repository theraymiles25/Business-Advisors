"""Diagram Builder Skill - Creates flowcharts, process maps, and org charts.

Uses matplotlib to render structured diagrams as PNG images. Supports
flowcharts, process maps, organizational charts, and simple entity
relationship diagrams.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class FlowNode:
    """A node in a flowchart or process map."""

    id: str
    label: str
    node_type: str = "process"  # process, decision, start, end, io
    color: str = ""
    metadata: dict = field(default_factory=dict)


@dataclass
class FlowEdge:
    """An edge connecting two nodes."""

    source: str
    target: str
    label: str = ""


@dataclass
class OrgNode:
    """A node in an organizational chart."""

    id: str
    name: str
    title: str = ""
    department: str = ""
    reports_to: str = ""


class DiagramBuilderSkill:
    """Creates visual diagrams (flowcharts, process maps, org charts) using matplotlib.

    Provides methods to define diagram structures programmatically and render
    them as PNG images suitable for embedding in reports.
    """

    # Default color scheme
    COLORS = {
        "process": "#4A90D9",
        "decision": "#F5A623",
        "start": "#7ED321",
        "end": "#D0021B",
        "io": "#9B59B6",
        "default": "#BDC3C7",
        "org_executive": "#1a1a2e",
        "org_manager": "#16213e",
        "org_staff": "#0f3460",
        "background": "#FFFFFF",
        "text": "#FFFFFF",
        "text_dark": "#222222",
        "edge": "#555555",
    }

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self) -> str:
        """Return a prompt for the LLM to describe diagram structures.

        Returns:
            A prompt instructing structured diagram output.
        """
        return (
            "When describing a process, workflow, or organizational structure, "
            "format it as a structured diagram specification:\n\n"
            "DIAGRAM TYPE: flowchart | process_map | org_chart\n\n"
            "NODES:\n"
            "- id: unique_id\n"
            "  label: Display Label\n"
            "  type: process | decision | start | end | io\n\n"
            "EDGES:\n"
            "- from: source_id\n"
            "  to: target_id\n"
            "  label: Optional edge label\n\n"
            "This structured format will be used to automatically generate "
            "visual diagrams for the report."
        )

    def format_context(self, nodes: list[FlowNode], edges: list[FlowEdge]) -> str:
        """Format diagram structure as a context string.

        Args:
            nodes: List of diagram nodes.
            edges: List of diagram edges.

        Returns:
            A formatted context string.
        """
        lines = ["DIAGRAM STRUCTURE:"]
        lines.append("Nodes:")
        for n in nodes:
            lines.append(f"  [{n.id}] {n.label} (type: {n.node_type})")
        lines.append("Edges:")
        for e in edges:
            edge_str = f"  {e.source} -> {e.target}"
            if e.label:
                edge_str += f' "{e.label}"'
            lines.append(edge_str)
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Flowchart / Process Map rendering
    # ------------------------------------------------------------------

    def render_flowchart(
        self,
        nodes: list[FlowNode],
        edges: list[FlowEdge],
        output_path: Path,
        title: str = "",
        figsize: tuple[int, int] = (12, 8),
    ) -> Path:
        """Render a flowchart as a PNG image.

        Nodes are laid out top-to-bottom using a simple topological layering.

        Args:
            nodes: List of FlowNode objects.
            edges: List of FlowEdge objects.
            output_path: File path for the output PNG.
            title: Optional chart title.
            figsize: Figure size in inches (width, height).

        Returns:
            Path to the generated PNG file.
        """
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches

        fig, ax = plt.subplots(1, 1, figsize=figsize)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")

        if title:
            ax.set_title(title, fontsize=16, fontweight="bold", pad=20)

        # Build adjacency and compute layers
        node_map = {n.id: n for n in nodes}
        layers = self._compute_layers(nodes, edges)

        # Calculate positions
        positions: dict[str, tuple[float, float]] = {}
        max_layer = max(layers.values()) if layers else 0
        layer_counts: dict[int, int] = {}
        layer_indices: dict[int, int] = {}

        for nid in layers:
            layer = layers[nid]
            layer_counts[layer] = layer_counts.get(layer, 0) + 1

        for nid in layers:
            layer = layers[nid]
            idx = layer_indices.get(layer, 0)
            layer_indices[layer] = idx + 1

            count = layer_counts[layer]
            x = 5.0 + (idx - (count - 1) / 2) * 2.5
            y = 9.0 - layer * (8.0 / max(max_layer, 1))
            positions[nid] = (x, y)

        # Draw edges first (behind nodes)
        for edge in edges:
            if edge.source in positions and edge.target in positions:
                x1, y1 = positions[edge.source]
                x2, y2 = positions[edge.target]
                ax.annotate(
                    "",
                    xy=(x2, y2 + 0.3),
                    xytext=(x1, y1 - 0.3),
                    arrowprops=dict(
                        arrowstyle="->",
                        color=self.COLORS["edge"],
                        lw=1.5,
                        connectionstyle="arc3,rad=0.1",
                    ),
                )
                if edge.label:
                    mid_x = (x1 + x2) / 2 + 0.2
                    mid_y = (y1 + y2) / 2
                    ax.text(
                        mid_x, mid_y, edge.label,
                        fontsize=8, ha="left", va="center",
                        color=self.COLORS["text_dark"],
                        fontstyle="italic",
                    )

        # Draw nodes
        for node in nodes:
            if node.id not in positions:
                continue
            x, y = positions[node.id]
            color = node.color or self.COLORS.get(node.node_type, self.COLORS["default"])
            text_color = self.COLORS["text"]

            if node.node_type == "decision":
                # Diamond shape
                diamond = mpatches.FancyBboxPatch(
                    (x - 0.9, y - 0.35), 1.8, 0.7,
                    boxstyle="round,pad=0.1",
                    facecolor=color, edgecolor="#333333", linewidth=1.5,
                )
                ax.add_patch(diamond)
            elif node.node_type in ("start", "end"):
                # Rounded rectangle
                rect = mpatches.FancyBboxPatch(
                    (x - 0.8, y - 0.3), 1.6, 0.6,
                    boxstyle="round,pad=0.15",
                    facecolor=color, edgecolor="#333333", linewidth=1.5,
                )
                ax.add_patch(rect)
            else:
                # Regular rectangle
                rect = mpatches.FancyBboxPatch(
                    (x - 0.9, y - 0.3), 1.8, 0.6,
                    boxstyle="square,pad=0.05",
                    facecolor=color, edgecolor="#333333", linewidth=1.5,
                )
                ax.add_patch(rect)

            ax.text(
                x, y, node.label,
                fontsize=9, ha="center", va="center",
                fontweight="bold", color=text_color,
                wrap=True,
            )

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(str(output_path), dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        logger.info("Flowchart saved to %s", output_path)
        return output_path

    # ------------------------------------------------------------------
    # Org Chart rendering
    # ------------------------------------------------------------------

    def render_org_chart(
        self,
        members: list[OrgNode],
        output_path: Path,
        title: str = "Organization Chart",
        figsize: tuple[int, int] = (14, 10),
    ) -> Path:
        """Render an organizational chart as a PNG image.

        Args:
            members: List of OrgNode objects with reports_to relationships.
            output_path: File path for the output PNG.
            title: Chart title.
            figsize: Figure size in inches.

        Returns:
            Path to the generated PNG file.
        """
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches

        fig, ax = plt.subplots(1, 1, figsize=figsize)
        ax.set_xlim(0, 14)
        ax.set_ylim(0, 10)
        ax.axis("off")
        ax.set_title(title, fontsize=16, fontweight="bold", pad=20)

        # Build tree structure
        member_map = {m.id: m for m in members}
        children: dict[str, list[str]] = {}
        roots: list[str] = []

        for m in members:
            if m.reports_to and m.reports_to in member_map:
                children.setdefault(m.reports_to, []).append(m.id)
            elif not m.reports_to:
                roots.append(m.id)

        # Compute positions via recursive layout
        positions: dict[str, tuple[float, float]] = {}
        self._layout_org_tree(roots, children, positions, x_start=1, x_end=13, y=9, y_step=2.0)

        # Draw edges
        for m in members:
            if m.reports_to and m.reports_to in positions and m.id in positions:
                px, py = positions[m.reports_to]
                cx, cy = positions[m.id]
                ax.plot(
                    [px, px, cx, cx],
                    [py - 0.4, (py + cy) / 2, (py + cy) / 2, cy + 0.4],
                    color=self.COLORS["edge"], linewidth=1.5,
                )

        # Draw nodes
        for m in members:
            if m.id not in positions:
                continue
            x, y = positions[m.id]

            # Color based on level
            depth = self._get_depth(m.id, member_map)
            if depth == 0:
                color = self.COLORS["org_executive"]
            elif depth == 1:
                color = self.COLORS["org_manager"]
            else:
                color = self.COLORS["org_staff"]

            box = mpatches.FancyBboxPatch(
                (x - 0.9, y - 0.4), 1.8, 0.8,
                boxstyle="round,pad=0.1",
                facecolor=color, edgecolor="#333333", linewidth=1.5,
            )
            ax.add_patch(box)

            ax.text(
                x, y + 0.1, m.name,
                fontsize=9, ha="center", va="center",
                fontweight="bold", color=self.COLORS["text"],
            )
            if m.title:
                ax.text(
                    x, y - 0.15, m.title,
                    fontsize=7, ha="center", va="center",
                    color="#CCCCCC",
                )

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(str(output_path), dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        logger.info("Org chart saved to %s", output_path)
        return output_path

    # ------------------------------------------------------------------
    # Convenience: process map from step list
    # ------------------------------------------------------------------

    def create_process_map(
        self,
        steps: list[str],
        output_path: Path,
        title: str = "Process Map",
    ) -> Path:
        """Create a simple linear process map from a list of step descriptions.

        Automatically adds start and end nodes and connects steps sequentially.

        Args:
            steps: Ordered list of process step descriptions.
            output_path: File path for the output PNG.
            title: Chart title.

        Returns:
            Path to the generated PNG.
        """
        nodes: list[FlowNode] = [FlowNode(id="start", label="Start", node_type="start")]
        edges: list[FlowEdge] = []

        for i, step in enumerate(steps):
            nid = f"step_{i}"
            nodes.append(FlowNode(id=nid, label=step, node_type="process"))
            prev = "start" if i == 0 else f"step_{i - 1}"
            edges.append(FlowEdge(source=prev, target=nid))

        nodes.append(FlowNode(id="end", label="End", node_type="end"))
        if steps:
            edges.append(FlowEdge(source=f"step_{len(steps) - 1}", target="end"))
        else:
            edges.append(FlowEdge(source="start", target="end"))

        return self.render_flowchart(nodes, edges, output_path, title=title)

    # ------------------------------------------------------------------
    # Internal layout helpers
    # ------------------------------------------------------------------

    def _compute_layers(
        self, nodes: list[FlowNode], edges: list[FlowEdge]
    ) -> dict[str, int]:
        """Compute topological layers for flowchart layout.

        Uses a simplified longest-path layering approach.

        Args:
            nodes: Flowchart nodes.
            edges: Flowchart edges.

        Returns:
            Dict mapping node id to layer number (0 = top).
        """
        adjacency: dict[str, list[str]] = {n.id: [] for n in nodes}
        in_degree: dict[str, int] = {n.id: 0 for n in nodes}

        for e in edges:
            if e.source in adjacency:
                adjacency[e.source].append(e.target)
            if e.target in in_degree:
                in_degree[e.target] += 1

        # BFS-based layering
        layers: dict[str, int] = {}
        queue = [nid for nid, deg in in_degree.items() if deg == 0]

        # If no root found, use first node
        if not queue and nodes:
            queue = [nodes[0].id]

        for nid in queue:
            layers[nid] = 0

        visited = set(queue)
        while queue:
            current = queue.pop(0)
            for neighbor in adjacency.get(current, []):
                new_layer = layers[current] + 1
                if neighbor not in layers or new_layer > layers[neighbor]:
                    layers[neighbor] = new_layer
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        # Assign any unvisited nodes
        max_layer = max(layers.values()) if layers else 0
        for n in nodes:
            if n.id not in layers:
                max_layer += 1
                layers[n.id] = max_layer

        return layers

    def _layout_org_tree(
        self,
        node_ids: list[str],
        children: dict[str, list[str]],
        positions: dict[str, tuple[float, float]],
        x_start: float,
        x_end: float,
        y: float,
        y_step: float,
    ) -> None:
        """Recursively compute positions for org chart nodes.

        Args:
            node_ids: Node IDs at the current level.
            children: Adjacency map of parent -> children.
            positions: Output dict that gets populated.
            x_start: Left x boundary.
            x_end: Right x boundary.
            y: Current y position.
            y_step: Vertical spacing between levels.
        """
        if not node_ids:
            return

        width = x_end - x_start
        spacing = width / len(node_ids)

        for i, nid in enumerate(node_ids):
            x = x_start + spacing * (i + 0.5)
            positions[nid] = (x, y)

            child_ids = children.get(nid, [])
            if child_ids:
                child_x_start = x - spacing / 2
                child_x_end = x + spacing / 2
                self._layout_org_tree(
                    child_ids, children, positions,
                    child_x_start, child_x_end,
                    y - y_step, y_step,
                )

    def _get_depth(self, node_id: str, member_map: dict[str, OrgNode]) -> int:
        """Get the depth of a node in the org tree (0 = root).

        Args:
            node_id: ID of the node.
            member_map: Map of all OrgNode objects by ID.

        Returns:
            Integer depth.
        """
        depth = 0
        current = member_map.get(node_id)
        visited: set[str] = set()
        while current and current.reports_to and current.reports_to in member_map:
            if current.id in visited:
                break  # prevent cycles
            visited.add(current.id)
            depth += 1
            current = member_map.get(current.reports_to)
        return depth
