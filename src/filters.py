from __future__ import annotations

import pandas as pd


def apply_filters(
    df: pd.DataFrame,
    bands: list[str] | None = None,
    devices: list[str] | None = None,
    rsrp_range: tuple[int, int] = (-140, -40),
    sinr_range: tuple[int, int] = (-10, 40),
    cell_query: str | None = None,
    weak_only: bool = False,
    min_download: int | float = 0,
) -> pd.DataFrame:
    """Apply all sidebar controls to the signal dataframe."""
    filtered = df.copy()
    if bands:
        filtered = filtered[filtered["Band"].isin(bands)]
    if devices:
        filtered = filtered[filtered["Device_Type"].isin(devices)]

    filtered = filtered[
        filtered["RSRP_dBm"].between(rsrp_range[0], rsrp_range[1])
        & filtered["SINR_dB"].between(sinr_range[0], sinr_range[1])
        & (filtered["Download_Mbps"] >= min_download)
    ]

    if cell_query:
        query = cell_query.strip()
        if query:
            filtered = filtered[filtered["CellID"].astype(str).str.contains(query, case=False)]

    if weak_only:
        filtered = filtered[filtered["weak_flag"]]

    return filtered.reset_index(drop=True)
