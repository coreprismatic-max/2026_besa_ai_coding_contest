from __future__ import annotations

from pathlib import Path

import pandas as pd


COLUMN_ALIASES = {
    "Latitude": {"Latitude", "latitude", "lat", "LAT"},
    "Longitude": {"Longitude", "longitude", "lon", "lng", "LON", "LNG"},
    "CellID": {"CellID", "Cell_ID", "cell_id", "cellid", "Cell Id"},
    "Band": {"Band", "band", "NR_Band"},
    "RSRP_dBm": {"RSRP_dBm", "RSRP", "rsrp", "rsrp_dbm"},
    "SINR_dB": {"SINR_dB", "SINR", "sinr", "sinr_db"},
    "Download_Mbps": {"Download_Mbps", "download_mbps", "DL_Mbps", "dl_mbps"},
    "Upload_Mbps": {"Upload_Mbps", "upload_mbps", "UL_Mbps", "ul_mbps"},
    "Device_Type": {"Device_Type", "Terminal_Type", "TerminalType", "device", "terminal"},
    "Timestamp": {"Timestamp", "time", "datetime", "DateTime"},
}

REQUIRED_COLUMNS = {"Latitude", "Longitude", "Band", "RSRP_dBm", "SINR_dB"}


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Rename known aliases to the canonical schema used by the dashboard."""
    rename_map: dict[str, str] = {}
    existing = set(df.columns)
    for canonical, aliases in COLUMN_ALIASES.items():
        match = next((column for column in existing if column in aliases), None)
        if match and match != canonical:
            rename_map[match] = canonical
    return df.rename(columns=rename_map)


def load_signal_data(path: str | Path) -> pd.DataFrame:
    """Read the signal CSV and validate the minimum fields needed for analysis."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"未找到数据文件：{csv_path}")

    df = pd.read_csv(csv_path)
    df = normalize_columns(df)
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        missing_text = ", ".join(sorted(missing))
        raise ValueError(f"数据缺少必要字段：{missing_text}")
    return df
