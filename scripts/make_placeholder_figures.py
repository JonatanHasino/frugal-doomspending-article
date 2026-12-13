"""Generate visible placeholder figures for material that is inserted manually."""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = "Times New Roman"

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"


def make_placeholder(
    path: Path,
    title: str,
    file_hint: str,
    instruction: str,
) -> None:
    fig, ax = plt.subplots(figsize=(12.8, 6.6))
    ax.set_facecolor("#f2f2f2")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.add_patch(
        Rectangle(
            (0.02, 0.03),
            0.96,
            0.94,
            fill=False,
            edgecolor="#7f7f7f",
            linewidth=2.2,
            linestyle=(0, (6, 4)),
        )
    )
    ax.text(
        0.5,
        0.70,
        title,
        ha="center",
        va="center",
        fontsize=18,
        fontweight="bold",
        color="#4d4d4d",
    )
    ax.text(
        0.5,
        0.55,
        file_hint,
        ha="center",
        va="center",
        fontsize=12,
        color="#666666",
        family="monospace",
    )
    ax.text(
        0.5,
        0.40,
        textwrap.fill(instruction, width=78),
        ha="center",
        va="center",
        fontsize=11.5,
        color="#666666",
        style="italic",
        linespacing=1.5,
    )
    ax.text(
        0.5,
        0.20,
        "PLACEHOLDER — ganti sebelum publikasi",
        ha="center",
        va="center",
        fontsize=10.5,
        color="#999999",
        fontweight="bold",
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"[OK] {path}")


def main() -> None:
    make_placeholder(
        FIGURES / "figure_c1_example_posts.png",
        "Contoh unggahan Threads per klaster",
        "figures/figure_c1_example_posts.png",
        "Isi dengan tangkapan layar anonim: 2 contoh Doom Spending dan 2 contoh Frugal Living. "
        "Hapus username, foto profil, dan tautan media.",
    )


if __name__ == "__main__":
    main()
