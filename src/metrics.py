from __future__ import annotations

import pandas as pd


def _safe_mean(series: pd.Series) -> float:
    return float(series.mean()) if not series.empty else 0.0


def compute_kpis(df: pd.DataFrame) -> dict[str, float | int]:
    """Compute dashboard KPI values from the currently filtered dataset."""
    if df.empty:
        return {
            "sample_count": 0,
            "avg_rsrp": 0.0,
            "avg_sinr": 0.0,
            "active_cells": 0,
            "avg_download": 0.0,
            "weak_ratio": 0.0,
            "data_quality": 0.0,
            "p95_download": 0.0,
            "excellent_ratio": 0.0,
        }

    required = ["Latitude", "Longitude", "RSRP_dBm", "SINR_dB", "Band"]
    non_null_ratio = df[required].notna().mean().mean() * 100
    return {
        "sample_count": int(len(df)),
        "avg_rsrp": _safe_mean(df["RSRP_dBm"]),
        "avg_sinr": _safe_mean(df["SINR_dB"]),
        "active_cells": int(df["CellID"].nunique()),
        "avg_download": _safe_mean(df["Download_Mbps"]),
        "weak_ratio": float((df["RSRP_dBm"] < -110).mean() * 100),
        "data_quality": float(non_null_ratio),
        "p95_download": float(df["Download_Mbps"].quantile(0.95)),
        "excellent_ratio": float((df["rsrp_level"] == "excellent").mean() * 100),
    }
