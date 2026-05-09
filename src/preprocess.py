from __future__ import annotations

import numpy as np
import pandas as pd


RSRP_COLORS = {
    "excellent": [0, 255, 140, 225],
    "good": [110, 255, 95, 215],
    "fair": [255, 220, 35, 215],
    "poor": [255, 125, 28, 225],
    "bad": [255, 45, 45, 235],
}

QUALITY_LABELS = {
    "excellent": "优秀",
    "good": "良好",
    "fair": "一般",
    "poor": "较差",
    "bad": "极差",
}

QUALITY_ORDER = [
    ("excellent", "优秀 >= -80"),
    ("good", "良好 -100~-80"),
    ("fair", "一般 -110~-100"),
    ("poor", "较差 -120~-110"),
    ("bad", "极差 < -120"),
]


def classify_rsrp(value: float) -> str:
    """Map RSRP to a stable signal-quality bucket."""
    if value >= -80:
        return "excellent"
    if value >= -100:
        return "good"
    if value >= -110:
        return "fair"
    if value >= -120:
        return "poor"
    return "bad"


def preprocess_signal_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw signal rows and add fields used by map layers and analytics."""
    clean = df.copy()
    numeric_columns = [
        "Latitude",
        "Longitude",
        "RSRP_dBm",
        "SINR_dB",
        "Download_Mbps",
        "Upload_Mbps",
    ]
    for column in numeric_columns:
        if column in clean.columns:
            clean[column] = pd.to_numeric(clean[column], errors="coerce")

    clean = clean.dropna(subset=["Latitude", "Longitude", "RSRP_dBm", "SINR_dB"])
    clean["RSRP_dBm"] = clean["RSRP_dBm"].clip(-140, -40)
    clean["SINR_dB"] = clean["SINR_dB"].clip(-10, 40)

    if "Download_Mbps" not in clean.columns:
        clean["Download_Mbps"] = np.maximum(10, (clean["SINR_dB"] + 12) * 28)
    clean["Download_Mbps"] = clean["Download_Mbps"].fillna(0).clip(0, 1500)

    if "Upload_Mbps" not in clean.columns:
        clean["Upload_Mbps"] = (clean["Download_Mbps"] * 0.18).clip(0, 240)
    clean["Upload_Mbps"] = clean["Upload_Mbps"].fillna(0).clip(0, 240)

    if "CellID" not in clean.columns:
        clean["CellID"] = "Unknown"
    clean["CellID"] = clean["CellID"].astype(str)

    if "Device_Type" not in clean.columns:
        clean["Device_Type"] = "Unknown"
    clean["Device_Type"] = clean["Device_Type"].fillna("Unknown").astype(str)

    if "Timestamp" in clean.columns:
        clean["Timestamp"] = pd.to_datetime(clean["Timestamp"], errors="coerce")
    else:
        clean["Timestamp"] = pd.date_range(
            "2026-05-08 09:00:00", periods=len(clean), freq="min"
        )

    clean["rsrp_level"] = clean["RSRP_dBm"].apply(classify_rsrp)
    clean["quality_label"] = clean["rsrp_level"].map(QUALITY_LABELS)
    clean["rsrp_color"] = clean["rsrp_level"].map(RSRP_COLORS)
    clean["height"] = np.clip(clean["Download_Mbps"], 10, 1000) * 1.04
    clean["signal_score"] = (
        ((clean["RSRP_dBm"] + 140) / 100 * 55)
        + ((clean["SINR_dB"] + 10) / 50 * 30)
        + (clean["Download_Mbps"] / 1500 * 15)
    ).clip(0, 100)
    clean["weak_flag"] = clean["RSRP_dBm"] < -110
    return clean.reset_index(drop=True)
