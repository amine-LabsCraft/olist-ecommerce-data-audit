"""Helpers de visualisation : style global, export systematique."""
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def setup_style(palette: dict):
    """Applique un style coherent a toutes les figures."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update({
        "figure.dpi": 100,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "font.size": 10,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "white",
    })


def save_fig(fig, name: str, figures_dir: Path):
    """Sauvegarde une figure en 300 DPI dans figures_dir."""
    figures_dir.mkdir(parents=True, exist_ok=True)
    out = figures_dir / name
    fig.tight_layout()
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print(f"[FIG] {out}")
    return out


def add_title(ax, title: str, subtitle: str = None):
    """Ajoute un titre + sous-titre a un axe matplotlib."""
    if subtitle:
        ax.set_title(f"{title}\n{subtitle}", loc="left")
    else:
        ax.set_title(title, loc="left")
