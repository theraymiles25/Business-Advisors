"""Data Visualizer Skill - Generates charts and graphs using matplotlib.

Produces bar charts, line charts, pie charts, radar/spider charts,
waterfall charts, and matrix heat maps. All charts follow consistent
branding and are rendered as PNG images.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Union

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for server-side rendering

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Brand color palette
# ---------------------------------------------------------------------------

BRAND_COLORS = [
    "#1a1a2e",  # deep navy
    "#16213e",  # dark blue
    "#0f3460",  # medium blue
    "#4A90D9",  # bright blue
    "#53a8b6",  # teal
    "#79c99e",  # green
    "#f5a623",  # amber
    "#e74c3c",  # red
    "#9b59b6",  # purple
    "#2ecc71",  # emerald
]

CHART_STYLE = {
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FAFAFA",
    "axes.edgecolor": "#CCCCCC",
    "axes.grid": True,
    "grid.color": "#EEEEEE",
    "grid.linewidth": 0.5,
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
}


@dataclass
class ChartData:
    """Container for chart data."""

    labels: list[str]
    values: list[float]
    series_name: str = ""
    colors: Optional[list[str]] = None


@dataclass
class MultiSeriesData:
    """Container for multi-series chart data."""

    labels: list[str]
    series: list[ChartData]


class DataVisualizerSkill:
    """Generates professional charts and graphs using matplotlib.

    All charts use consistent branding colors and styling. Output is
    saved as PNG images suitable for embedding in PDF or Markdown reports.
    """

    def __init__(self, default_figsize: tuple[int, int] = (10, 6)):
        """Initialize the data visualizer.

        Args:
            default_figsize: Default figure size in inches (width, height).
        """
        self.default_figsize = default_figsize

    # ------------------------------------------------------------------
    # Prompt generation
    # ------------------------------------------------------------------

    def get_prompt(self) -> str:
        """Return a prompt instructing the LLM to output chart-ready data.

        Returns:
            A prompt string.
        """
        return (
            "When presenting data that would benefit from visualization, "
            "format it as structured chart data using this format:\n\n"
            "CHART: [chart_type]\n"
            "TITLE: [descriptive title]\n"
            "DATA:\n"
            "  labels: [label1, label2, ...]\n"
            "  values: [value1, value2, ...]\n"
            "  series_name: [optional series name]\n\n"
            "Supported chart types: bar, horizontal_bar, line, pie, "
            "stacked_bar, grouped_bar, radar, waterfall\n\n"
            "For multi-series charts:\n"
            "DATA:\n"
            "  labels: [label1, label2, ...]\n"
            "  series:\n"
            "    - name: Series 1\n"
            "      values: [v1, v2, ...]\n"
            "    - name: Series 2\n"
            "      values: [v1, v2, ...]\n"
        )

    def format_context(self, data: Union[ChartData, MultiSeriesData]) -> str:
        """Format chart data as a context string.

        Args:
            data: Chart data to format.

        Returns:
            A context string.
        """
        if isinstance(data, ChartData):
            return (
                f"Chart Data ({data.series_name}):\n"
                f"  Labels: {', '.join(data.labels)}\n"
                f"  Values: {', '.join(str(v) for v in data.values)}"
            )
        lines = [f"Multi-Series Chart Data:"]
        lines.append(f"  Labels: {', '.join(data.labels)}")
        for s in data.series:
            lines.append(f"  {s.series_name}: {', '.join(str(v) for v in s.values)}")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Chart generation methods
    # ------------------------------------------------------------------

    def bar_chart(
        self,
        data: ChartData,
        output_path: Path,
        title: str = "",
        ylabel: str = "",
        xlabel: str = "",
        value_format: str = "",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a vertical bar chart.

        Args:
            data: Chart data with labels and values.
            output_path: File path for the output PNG.
            title: Chart title.
            ylabel: Y-axis label.
            xlabel: X-axis label.
            value_format: Format string for value labels (e.g., '${:,.0f}', '{:.1f}%').
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)
            colors = data.colors or BRAND_COLORS[: len(data.labels)]

            bars = ax.bar(data.labels, data.values, color=colors, edgecolor="white", linewidth=0.5)

            if value_format:
                for bar, val in zip(bars, data.values):
                    ax.text(
                        bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + max(data.values) * 0.02,
                        value_format.format(val),
                        ha="center", va="bottom", fontsize=9, fontweight="bold",
                    )

            if title:
                ax.set_title(title, pad=15)
            if ylabel:
                ax.set_ylabel(ylabel)
            if xlabel:
                ax.set_xlabel(xlabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.xticks(rotation=45 if len(data.labels) > 6 else 0, ha="right")
            plt.tight_layout()

            return self._save(fig, output_path)

    def horizontal_bar_chart(
        self,
        data: ChartData,
        output_path: Path,
        title: str = "",
        xlabel: str = "",
        value_format: str = "",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a horizontal bar chart.

        Args:
            data: Chart data.
            output_path: Output PNG path.
            title: Chart title.
            xlabel: X-axis label.
            value_format: Format string for value labels.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)
            colors = data.colors or BRAND_COLORS[: len(data.labels)]

            y_pos = range(len(data.labels))
            bars = ax.barh(y_pos, data.values, color=colors, edgecolor="white", linewidth=0.5)
            ax.set_yticks(y_pos)
            ax.set_yticklabels(data.labels)

            if value_format:
                for bar, val in zip(bars, data.values):
                    ax.text(
                        bar.get_width() + max(data.values) * 0.02,
                        bar.get_y() + bar.get_height() / 2,
                        value_format.format(val),
                        ha="left", va="center", fontsize=9, fontweight="bold",
                    )

            if title:
                ax.set_title(title, pad=15)
            if xlabel:
                ax.set_xlabel(xlabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.tight_layout()

            return self._save(fig, output_path)

    def line_chart(
        self,
        data: Union[ChartData, MultiSeriesData],
        output_path: Path,
        title: str = "",
        ylabel: str = "",
        xlabel: str = "",
        show_markers: bool = True,
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a line chart (single or multi-series).

        Args:
            data: Single or multi-series chart data.
            output_path: Output PNG path.
            title: Chart title.
            ylabel: Y-axis label.
            xlabel: X-axis label.
            show_markers: Whether to show data point markers.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)

            if isinstance(data, ChartData):
                series_list = [data]
                labels = data.labels
            else:
                series_list = data.series
                labels = data.labels

            for i, series in enumerate(series_list):
                color = BRAND_COLORS[i % len(BRAND_COLORS)]
                marker = "o" if show_markers else None
                ax.plot(
                    labels, series.values,
                    color=color, marker=marker, linewidth=2,
                    markersize=6, label=series.series_name or f"Series {i + 1}",
                )

            if len(series_list) > 1:
                ax.legend(loc="best", framealpha=0.9)

            if title:
                ax.set_title(title, pad=15)
            if ylabel:
                ax.set_ylabel(ylabel)
            if xlabel:
                ax.set_xlabel(xlabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.xticks(rotation=45 if len(labels) > 8 else 0, ha="right")
            plt.tight_layout()

            return self._save(fig, output_path)

    def pie_chart(
        self,
        data: ChartData,
        output_path: Path,
        title: str = "",
        show_pct: bool = True,
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a pie chart.

        Args:
            data: Chart data with labels and values.
            output_path: Output PNG path.
            title: Chart title.
            show_pct: Whether to show percentage labels.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or (8, 8))
            colors = data.colors or BRAND_COLORS[: len(data.labels)]

            autopct = "%1.1f%%" if show_pct else None
            wedges, texts, autotexts = ax.pie(
                data.values, labels=data.labels, colors=colors,
                autopct=autopct, startangle=90,
                pctdistance=0.75, labeldistance=1.1,
                wedgeprops=dict(linewidth=1, edgecolor="white"),
            )

            if autotexts:
                for t in autotexts:
                    t.set_fontsize(9)
                    t.set_fontweight("bold")

            if title:
                ax.set_title(title, pad=20, fontsize=14, fontweight="bold")

            plt.tight_layout()
            return self._save(fig, output_path)

    def grouped_bar_chart(
        self,
        data: MultiSeriesData,
        output_path: Path,
        title: str = "",
        ylabel: str = "",
        xlabel: str = "",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a grouped bar chart for comparing multiple series.

        Args:
            data: Multi-series chart data.
            output_path: Output PNG path.
            title: Chart title.
            ylabel: Y-axis label.
            xlabel: X-axis label.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)

            x = np.arange(len(data.labels))
            n_series = len(data.series)
            width = 0.8 / n_series

            for i, series in enumerate(data.series):
                offset = (i - (n_series - 1) / 2) * width
                color = BRAND_COLORS[i % len(BRAND_COLORS)]
                ax.bar(
                    x + offset, series.values, width,
                    label=series.series_name or f"Series {i + 1}",
                    color=color, edgecolor="white", linewidth=0.5,
                )

            ax.set_xticks(x)
            ax.set_xticklabels(data.labels, rotation=45 if len(data.labels) > 6 else 0, ha="right")
            ax.legend(loc="best")

            if title:
                ax.set_title(title, pad=15)
            if ylabel:
                ax.set_ylabel(ylabel)
            if xlabel:
                ax.set_xlabel(xlabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.tight_layout()

            return self._save(fig, output_path)

    def stacked_bar_chart(
        self,
        data: MultiSeriesData,
        output_path: Path,
        title: str = "",
        ylabel: str = "",
        xlabel: str = "",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a stacked bar chart.

        Args:
            data: Multi-series chart data.
            output_path: Output PNG path.
            title: Chart title.
            ylabel: Y-axis label.
            xlabel: X-axis label.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)

            bottom = np.zeros(len(data.labels))

            for i, series in enumerate(data.series):
                color = BRAND_COLORS[i % len(BRAND_COLORS)]
                ax.bar(
                    data.labels, series.values, bottom=bottom,
                    label=series.series_name or f"Series {i + 1}",
                    color=color, edgecolor="white", linewidth=0.5,
                )
                bottom += np.array(series.values)

            ax.legend(loc="best")

            if title:
                ax.set_title(title, pad=15)
            if ylabel:
                ax.set_ylabel(ylabel)
            if xlabel:
                ax.set_xlabel(xlabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.xticks(rotation=45 if len(data.labels) > 6 else 0, ha="right")
            plt.tight_layout()

            return self._save(fig, output_path)

    def radar_chart(
        self,
        data: ChartData,
        output_path: Path,
        title: str = "",
        max_value: float = 10.0,
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a radar/spider chart.

        Args:
            data: Chart data (labels are categories, values are scores).
            output_path: Output PNG path.
            title: Chart title.
            max_value: Maximum scale value for the radar axes.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(
                figsize=figsize or (8, 8),
                subplot_kw=dict(projection="polar"),
            )

            n = len(data.labels)
            angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
            values = data.values + [data.values[0]]  # close the polygon
            angles += angles[:1]

            ax.fill(angles, values, color=BRAND_COLORS[0], alpha=0.25)
            ax.plot(angles, values, color=BRAND_COLORS[0], linewidth=2)
            ax.scatter(angles[:-1], data.values, color=BRAND_COLORS[0], s=40, zorder=5)

            ax.set_xticks(angles[:-1])
            ax.set_xticklabels(data.labels, fontsize=10)
            ax.set_ylim(0, max_value)
            ax.set_yticks(np.linspace(0, max_value, 5))

            if title:
                ax.set_title(title, pad=30, fontsize=14, fontweight="bold")

            plt.tight_layout()
            return self._save(fig, output_path)

    def waterfall_chart(
        self,
        data: ChartData,
        output_path: Path,
        title: str = "",
        ylabel: str = "",
        value_format: str = "${:,.0f}",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a waterfall chart showing incremental changes.

        The first value is treated as the starting point. Each subsequent
        value represents the change (positive or negative). The final bar
        shows the resulting total.

        Args:
            data: Chart data where values represent changes (first = base).
            output_path: Output PNG path.
            title: Chart title.
            ylabel: Y-axis label.
            value_format: Format string for value labels.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or self.default_figsize)

            cumulative = [0.0]
            for v in data.values:
                cumulative.append(cumulative[-1] + v)

            n = len(data.labels)
            for i in range(n):
                bottom = cumulative[i]
                height = data.values[i]

                if i == 0:
                    color = BRAND_COLORS[0]  # starting value
                elif i == n - 1:
                    color = BRAND_COLORS[0]  # total
                    bottom = 0
                    height = cumulative[i + 1]
                elif height >= 0:
                    color = BRAND_COLORS[5]  # positive = green
                else:
                    color = BRAND_COLORS[7]  # negative = red
                    bottom = cumulative[i + 1]
                    height = abs(height)

                ax.bar(
                    data.labels[i], height, bottom=bottom,
                    color=color, edgecolor="white", linewidth=0.5,
                )

                # Value label
                label_y = bottom + height + max(abs(v) for v in data.values) * 0.02
                ax.text(
                    i, label_y, value_format.format(data.values[i]),
                    ha="center", va="bottom", fontsize=8, fontweight="bold",
                )

            if title:
                ax.set_title(title, pad=15)
            if ylabel:
                ax.set_ylabel(ylabel)

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            plt.xticks(rotation=45 if n > 6 else 0, ha="right")
            plt.tight_layout()

            return self._save(fig, output_path)

    def matrix_heatmap(
        self,
        row_labels: list[str],
        col_labels: list[str],
        values: list[list[float]],
        output_path: Path,
        title: str = "",
        value_format: str = "{:.1f}",
        cmap: str = "YlOrRd",
        figsize: Optional[tuple[int, int]] = None,
    ) -> Path:
        """Generate a matrix heat map.

        Args:
            row_labels: Labels for rows.
            col_labels: Labels for columns.
            values: 2D list of values (rows x cols).
            output_path: Output PNG path.
            title: Chart title.
            value_format: Format string for cell values.
            cmap: Matplotlib colormap name.
            figsize: Override figure size.

        Returns:
            Path to the generated PNG.
        """
        with plt.style.context(CHART_STYLE):
            fig, ax = plt.subplots(figsize=figsize or (10, 8))

            arr = np.array(values)
            im = ax.imshow(arr, cmap=cmap, aspect="auto")

            ax.set_xticks(range(len(col_labels)))
            ax.set_xticklabels(col_labels, rotation=45, ha="right")
            ax.set_yticks(range(len(row_labels)))
            ax.set_yticklabels(row_labels)

            # Add value annotations
            for i in range(len(row_labels)):
                for j in range(len(col_labels)):
                    val = values[i][j]
                    text_color = "white" if val > (arr.max() + arr.min()) / 2 else "black"
                    ax.text(
                        j, i, value_format.format(val),
                        ha="center", va="center", fontsize=9,
                        color=text_color, fontweight="bold",
                    )

            fig.colorbar(im, ax=ax, shrink=0.8)

            if title:
                ax.set_title(title, pad=15)

            plt.tight_layout()
            return self._save(fig, output_path)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _save(self, fig: plt.Figure, output_path: Path) -> Path:
        """Save a matplotlib figure to a PNG file.

        Args:
            fig: The matplotlib figure.
            output_path: File path for the output.

        Returns:
            The output path.
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(str(output_path), dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        logger.info("Chart saved to %s", output_path)
        return output_path
