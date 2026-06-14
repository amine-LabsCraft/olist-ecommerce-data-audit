"""Utilitaires generaux : formatage, intervalles de confiance."""
import numpy as np
from scipy import stats


def fmt_brl(x: float) -> str:
    """Formate un montant en BRL."""
    return f"R$ {x:,.2f}"


def fmt_pct(x: float, decimals: int = 1) -> str:
    """Formate un ratio (0..1) en pourcentage."""
    return f"{x * 100:.{decimals}f}%"


def proportion_ci(successes: int, n: int, alpha: float = 0.05):
    """IC de Wilson pour une proportion. Retourne (low, high)."""
    if n == 0:
        return (0.0, 0.0)
    p = successes / n
    z = stats.norm.ppf(1 - alpha / 2)
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    margin = (z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))) / denom
    return (max(0.0, center - margin), min(1.0, center + margin))


def mean_ci(values, alpha: float = 0.05):
    """IC de Student pour la moyenne. Retourne (mean, low, high)."""
    values = np.asarray(values, dtype=float)
    values = values[~np.isnan(values)]
    n = len(values)
    if n < 2:
        m = values.mean() if n else np.nan
        return (m, m, m)
    m = values.mean()
    se = values.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf(1 - alpha / 2, n - 1)
    return (m, m - t * se, m + t * se)
