from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd


@dataclass
class DashboardSpec:
    title: str
    x_label: str = "time"
    y_label: str = "value"


def build_mock_timeseries(
    signals: List[str],
    seed: int = 123,
    periods: int = 30,
    freq: str = "D",
) -> pd.DataFrame:
    """Create a small mock dataset for notebook/plotting.

    The goal is Kaggle-friendly visualizations without requiring live scraping.
    """

    rng = np.random.default_rng(seed + len(signals))

    idx = pd.date_range(end=pd.Timestamp.today().normalize(), periods=periods, freq=freq)

    # Map each signal to a column weight.
    # Keep it intentionally simple and stable.
    weights = {
        "fiyat oynaklığı artıyor": 0.35,
        "talep mevsimsellik gösteriyor": 0.25,
        "rekabet yoğunlaşıyor": 0.2,
        "müşteri edinimi maliyeti yükseliyor": 0.3,
        "iade oranları değişken": 0.15,
        "stok devir hızı iyileşiyor": 0.22,
    }

    w = np.array([weights.get(s, 0.18) for s in signals], dtype=float)
    w = w / (w.sum() + 1e-9)

    base = rng.normal(0, 1, size=periods)

    season = np.sin(np.linspace(0, 3 * np.pi, periods)) * 1.2
    trend = np.linspace(-0.8, 1.2, periods)
    noise = rng.normal(0, 0.35, size=periods)

    # Combine: weighted sum + transforms
    combined = base * 0.25 + season * w.mean() + trend * (w.sum()) * 0.2 + noise

    # Create interpretable mock KPIs.
    price_index = 100 + np.cumsum(combined) * 0.5
    demand_index = 80 + np.cumsum(season * w[0] if len(w) else 0.2) * 0.4 + rng.normal(0, 2, periods)
    competition_index = 60 + np.maximum(0, np.cumsum((noise + trend) * 0.2)) + rng.normal(0, 1.5, periods)

    return pd.DataFrame(
        {
            "date": idx,
            "price_index": price_index,
            "demand_index": demand_index,
            "competition_index": competition_index,
        }
    )


def compute_insight_table(df: pd.DataFrame) -> pd.DataFrame:
    """Basic analytics summary suitable for table display."""

    out = []
    for col in ["price_index", "demand_index", "competition_index"]:
        s = df[col]
        out.append(
            {
                "metric": col.replace("_", " "),
                "mean": float(s.mean()),
                "std": float(s.std()),
                "min": float(s.min()),
                "max": float(s.max()),
                "last": float(s.iloc[-1]),
            }
        )
    return pd.DataFrame(out).sort_values("last", ascending=False).reset_index(drop=True)


def compute_correlations(df: pd.DataFrame) -> Tuple[pd.DataFrame, List[str]]:
    corr = df[["price_index", "demand_index", "competition_index"]].corr(numeric_only=True)

    # Identify strongest pair
    pairs = []
    cols = list(corr.columns)
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            pairs.append((cols[i], cols[j], float(corr.iloc[i, j])))

    pairs.sort(key=lambda x: abs(x[2]), reverse=True)
    top_pair = pairs[0:1]

    top_descriptions = [f"{a} vs {b}" for a, b, _ in top_pair]
    return corr, top_descriptions


def build_kaggle_payload(result: Dict[str, Any]) -> Dict[str, Any]:
    # Helper to keep app.py and notebook consistent.
    signals = result.get("signals") or result.get("analysis_context", {}).get("signals") or []
    return {"signals": signals}

