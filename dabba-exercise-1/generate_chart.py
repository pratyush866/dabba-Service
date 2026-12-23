"""Generate an executive-grade Nashik district campus intake bar chart (nashik_chart.png)."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches


def main() -> None:
    """Build and save a publication-quality nashik_chart.png with exact table-matched values."""
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]

    campuses = [
        "Sandip Foundation Campus\n(SITRC 960 + SIEM 720)",
        "K. K. Wagh Institute\n(KKWIEER, Panchavati)",
        "MVP Samaj's KBTCOE\n(Gangapur Road)",
    ]
    intakes = [1680, 1140, 1020]
    district_total = 10710

    # Pro executive palette: vibrant royal indigo highlight for target grouped campus, cool slate for benchmarks
    bar_colors = ["#2563EB", "#334155", "#64748B"]
    edge_colors = ["#1E40AF", "#1E293B", "#475569"]
    roles = ["Grouped Target (#1)", "Biggest Single (#2)", "2nd Biggest Single (#3)"]

    fig, ax = plt.subplots(figsize=(10.5, 6.4), dpi=300)
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#FFFFFF")

    # Subtle plot border & grid
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["left"].set_linewidth(1.0)
    ax.spines["bottom"].set_color("#94A3B8")
    ax.spines["bottom"].set_linewidth(1.2)

    ax.grid(axis="y", linestyle=(0, (4, 4)), linewidth=0.8, color="#E2E8F0", zorder=0)
    ax.set_axisbelow(True)

    bars = ax.bar(
        campuses,
        intakes,
        width=0.46,
        color=bar_colors,
        edgecolor=edge_colors,
        linewidth=1.2,
        zorder=3,
    )

    # Strictly start Y-axis at 0 with balanced headroom
    ax.set_ylim(0, 2050)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(300))
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("{x:,.0f}"))

    ax.set_ylabel(
        "Annual UG Intake (Sanctioned Seats / Students)",
        fontsize=11,
        fontweight="bold",
        color="#1E293B",
        labelpad=12,
    )
    ax.tick_params(axis="x", labelsize=10.5, colors="#0F172A", length=0, pad=10)
    ax.tick_params(axis="y", labelsize=9.5, colors="#475569", length=4, color="#CBD5E1")

    # Clean highlight badge behind the grouped campus bar label + value callouts
    for idx, (bar, val, role) in enumerate(zip(bars, intakes, roles)):
        x_pos = bar.get_x() + bar.get_width() / 2
        share = (val / district_total) * 100
        badge_bg = "#EFF6FF" if idx == 0 else "#F1F5F9"
        badge_edge = "#93C5FD" if idx == 0 else "#CBD5E1"
        txt_color = "#1D4ED8" if idx == 0 else "#0F172A"

        ax.text(
            x_pos,
            val + 48,
            f"{val:,} seats\n({share:.1f}% of district)",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color=txt_color,
            bbox=dict(
                boxstyle="round,pad=0.35",
                facecolor=badge_bg,
                edgecolor=badge_edge,
                linewidth=0.9,
            ),
            zorder=4,
        )

        # Role pill inside the top of each bar for instant visual hierarchy
        ax.text(
            x_pos,
            val - 95,
            role,
            ha="center",
            va="top",
            fontsize=8.8,
            fontweight="bold",
            color="#FFFFFF",
            zorder=4,
        )

    # Difference callout arrow comparing grouped campus vs biggest single campus
    ax.annotate(
        "+540 (+47.4%)\nvs. KKWIEER",
        xy=(0, 1680),
        xytext=(0.56, 1790),
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        color="#1D4ED8",
        arrowprops=dict(
            arrowstyle="->",
            connectionstyle="arc3,rad=-0.18",
            color="#2563EB",
            lw=1.3,
        ),
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#DBEAFE", edgecolor="#93C5FD", lw=0.8),
        zorder=5,
    )

    # Executive Title (WHAT, WHERE, YEAR) & Subtitle
    fig.text(
        0.07,
        0.935,
        "Engineering Student Intake by Campus, Nashik District – 2026",
        fontsize=15.5,
        fontweight="bold",
        color="#0F172A",
    )
    fig.text(
        0.07,
        0.892,
        "Comparing the grouped Sandip Foundation Campus (SITRC + SIEM) against the top two individual colleges",
        fontsize=10.5,
        color="#475569",
    )

    # Legend pill at top-right
    grouped_patch = mpatches.Patch(facecolor="#2563EB", edgecolor="#1E40AF", label="Grouped Campus (Target Kitchen Zone)")
    single_patch = mpatches.Patch(facecolor="#334155", edgecolor="#1E293B", label="Single College Benchmark")
    ax.legend(
        handles=[grouped_patch, single_patch],
        loc="upper right",
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#E2E8F0",
        fontsize=9,
    )

    # Footer caption
    fig.text(
        0.07,
        0.025,
        "Source: Compiled DTE Maharashtra / AICTE UG intake data (Nashik District: 19 colleges, 10,710 total intake). Y-axis strictly starts at 0. [VERIFY against course file]",
        fontsize=8.3,
        color="#64748B",
        style="italic",
    )

    plt.subplots_adjust(left=0.10, right=0.96, top=0.84, bottom=0.15)
    out_path = Path(__file__).resolve().parent / "nashik_chart.png"
    fig.savefig(out_path, dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved pro chart to: {out_path}")


if __name__ == "__main__":
    main()
