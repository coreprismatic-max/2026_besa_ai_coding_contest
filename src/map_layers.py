from __future__ import annotations

import pydeck as pdk
import pandas as pd


TOOLTIP = {
    "html": """
    <b>Cell ID:</b> {CellID}<br/>
    <b>Band:</b> {Band}<br/>
    <b>RSRP:</b> {RSRP_dBm} dBm<br/>
    <b>SINR:</b> {SINR_dB} dB<br/>
    <b>Download:</b> {Download_Mbps} Mbps<br/>
    <b>Device:</b> {Device_Type}<br/>
    <b>Status:</b> {quality_label}
    """,
    "style": {
        "backgroundColor": "rgba(3, 12, 30, 0.94)",
        "color": "#e0f2fe",
        "border": "1px solid rgba(0, 217, 255, 0.58)",
        "borderRadius": "8px",
        "fontFamily": "Inter, Microsoft YaHei, sans-serif",
    },
}


MATERIAL = {
    "ambient": 0.38,
    "diffuse": 0.72,
    "shininess": 18,
    "specularColor": [80, 210, 255],
}


def build_deck(
    df: pd.DataFrame,
    mode: str = "tower",
    show_columns: bool = True,
    show_points: bool = True,
    show_heatmap: bool = True,
) -> pdk.Deck:
    """Build the command-screen PyDeck view with optional 3D layers."""
    center_lat = float(df["Latitude"].mean())
    center_lon = float(df["Longitude"].mean())
    layers = []

    if show_heatmap:
        weak_df = df[df["RSRP_dBm"] < -110]
        if not weak_df.empty:
            layers.append(
                pdk.Layer(
                    "HeatmapLayer",
                    data=weak_df,
                    get_position=["Longitude", "Latitude"],
                    get_weight=1,
                    radius_pixels=70,
                    intensity=1.2,
                    threshold=0.18,
                )
            )

    if mode == "mountain" and show_columns:
        layers.append(
            pdk.Layer(
                "HexagonLayer",
                data=df,
                get_position=["Longitude", "Latitude"],
                get_elevation_weight="Download_Mbps",
                get_color_weight="signal_score",
                elevation_aggregation=pdk.types.String("MEAN"),
                color_aggregation=pdk.types.String("MEAN"),
                radius=150,
                elevation_scale=18,
                elevation_range=[80, 3600],
                extruded=True,
                pickable=True,
                coverage=0.78,
                opacity=0.88,
                lower_percentile=2,
                upper_percentile=98,
                material=MATERIAL,
                color_range=[
                    [18, 82, 134, 178],
                    [8, 126, 174, 196],
                    [0, 174, 208, 214],
                    [0, 225, 184, 224],
                    [246, 204, 74, 232],
                    [239, 95, 67, 238],
                ],
            )
        )

    if mode == "surface" and show_columns:
        layers.append(
            pdk.Layer(
                "GridLayer",
                data=df,
                get_position=["Longitude", "Latitude"],
                get_elevation_weight="Download_Mbps",
                get_color_weight="signal_score",
                elevation_aggregation=pdk.types.String("MEAN"),
                color_aggregation=pdk.types.String("MEAN"),
                cell_size=95,
                elevation_scale=14,
                extruded=True,
                pickable=True,
                coverage=0.84,
                opacity=0.84,
                lower_percentile=2,
                upper_percentile=98,
                material=MATERIAL,
                color_range=[
                    [14, 74, 124, 170],
                    [7, 113, 166, 190],
                    [0, 163, 202, 208],
                    [0, 216, 188, 220],
                    [250, 204, 72, 230],
                    [240, 91, 75, 236],
                ],
            )
        )

    if show_columns and mode == "tower":
        layers.append(
            pdk.Layer(
                "ColumnLayer",
                data=df,
                get_position=["Longitude", "Latitude"],
                get_elevation="height",
                elevation_scale=0.72,
                radius=28,
                get_fill_color="rsrp_color",
                pickable=True,
                auto_highlight=True,
                opacity=0.78,
                disk_resolution=6,
                stroked=False,
            )
        )

    if show_points:
        layers.append(
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position=["Longitude", "Latitude"],
                get_radius=20,
                get_fill_color="rsrp_color",
                stroked=False,
                pickable=True,
                auto_highlight=True,
                opacity=0.42 if mode == "tower" else 0.20,
            )
        )

    view_state = pdk.ViewState(
        latitude=center_lat,
        longitude=center_lon,
        zoom=11.1 if mode == "tower" else 11.35,
        pitch=55 if mode == "tower" else 66,
        bearing=-28 if mode == "tower" else -36,
    )

    return pdk.Deck(
        layers=layers,
        initial_view_state=view_state,
        map_style="dark",
        tooltip=TOOLTIP,
    )
