from __future__ import annotations

from datetime import datetime
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

from src.charts import (
    build_band_distribution,
    build_device_distribution,
    build_signal_trend,
    build_weak_coverage_bar,
)
from src.data_loader import load_signal_data
from src.filters import apply_filters
from src.map_layers import build_deck
from src.metrics import compute_kpis
from src.preprocess import QUALITY_ORDER, preprocess_signal_data
from src.styles import inject_global_styles


DATA_PATH = Path("data/signal_samples.csv")


st.set_page_config(
    page_title="5G 路测信号可视化指挥大屏",
    page_icon="5G",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(show_spinner=False)
def get_data(path: str) -> pd.DataFrame:
    """Load and enrich the road-test signal dataset once per Streamlit session."""
    raw_df = load_signal_data(path)
    return preprocess_signal_data(raw_df)


def render_header(df: pd.DataFrame) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    center_lat = df["Latitude"].mean()
    center_lon = df["Longitude"].mean()
    st.markdown(
        f"""
        <section class="hero-header">
          <div class="system-pill"><span class="status-dot"></span>ONLINE / ROAD TEST LINK</div>
          <div class="hero-title">5G 路测信号可视化指挥大屏</div>
          <div class="hero-meta">
            <span>城市：上海核心城区</span>
            <span>中心坐标：{center_lat:.4f}, {center_lon:.4f}</span>
            <span>刷新：{timestamp}</span>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_cards(filtered_df: pd.DataFrame) -> None:
    kpis = compute_kpis(filtered_df)
    card_specs = [
        ("总采样点", f"{kpis['sample_count']:,}", "POINTS", "+12.6%"),
        ("平均 RSRP", f"{kpis['avg_rsrp']:.1f} dBm", "COVERAGE", "+3.2 dB"),
        ("平均 SINR", f"{kpis['avg_sinr']:.1f} dB", "QUALITY", "+8.4%"),
        ("活跃小区", f"{kpis['active_cells']:,}", "CELLS", "稳定"),
        ("平均下载", f"{kpis['avg_download']:.1f} Mbps", "THROUGHPUT", "+18.9%"),
    ]
    cols = st.columns(5, gap="medium")
    for col, (label, value, tag, delta) in zip(cols, card_specs):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                  <div class="kpi-tag">{tag}</div>
                  <div class="kpi-value">{value}</div>
                  <div class="kpi-label">{label}<span>{delta}</span></div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_sidebar(df: pd.DataFrame) -> dict:
    with st.sidebar:
        st.markdown('<div class="side-title">指挥筛选台</div>', unsafe_allow_html=True)
        st.caption("所有条件会实时联动地图、图表、KPI 和明细表。")

        bands = sorted(df["Band"].dropna().unique().tolist())
        devices = sorted(df["Device_Type"].dropna().unique().tolist())
        rsrp_min = int(df["RSRP_dBm"].min())
        rsrp_max = int(df["RSRP_dBm"].max())

        selected_bands = st.multiselect("频段 Band", bands, default=bands)
        selected_devices = st.multiselect("终端类型", devices, default=devices)
        rsrp_range = st.slider(
            "RSRP 范围 dBm",
            min_value=-140,
            max_value=-40,
            value=(rsrp_min, rsrp_max),
            step=1,
        )
        sinr_range = st.slider(
            "SINR 范围 dB",
            min_value=-10,
            max_value=40,
            value=(int(df["SINR_dB"].min()), int(df["SINR_dB"].max())),
            step=1,
        )
        cell_query = st.text_input("Cell ID 搜索", placeholder="输入部分 Cell ID")

        st.markdown("---")
        st.markdown("#### 地图图层")
        show_columns = st.toggle("3D 主体层", value=True)
        show_points = st.toggle("采样点云", value=True)
        show_heatmap = st.toggle("弱覆盖热力", value=True)
        weak_only = st.toggle("仅看弱覆盖", value=False)

        st.markdown("---")
        min_download = st.slider(
            "最低下载速率 Mbps",
            min_value=0,
            max_value=int(max(1, df["Download_Mbps"].max())),
            value=0,
            step=10,
        )

    return {
        "bands": selected_bands,
        "devices": selected_devices,
        "rsrp_range": rsrp_range,
        "sinr_range": sinr_range,
        "cell_query": cell_query,
        "show_columns": show_columns,
        "show_points": show_points,
        "show_heatmap": show_heatmap,
        "weak_only": weak_only,
        "min_download": min_download,
    }


def render_quality_legend() -> None:
    legend = "".join(
        f'<span class="legend-item legend-{key}">{label}</span>'
        for key, label in QUALITY_ORDER
    )
    st.markdown(f'<div class="legend-row">{legend}</div>', unsafe_allow_html=True)


def render_table(filtered_df: pd.DataFrame) -> None:
    table_df = (
        filtered_df.sort_values(["weak_flag", "RSRP_dBm"], ascending=[False, True])
        .head(160)
        .copy()
    )
    headers = [
        ("Timestamp", "时间"),
        ("CellID", "Cell ID"),
        ("Band", "频段"),
        ("RSRP_dBm", "RSRP"),
        ("SINR_dB", "SINR"),
        ("Download_Mbps", "下载"),
        ("Device_Type", "终端"),
        ("quality_label", "状态"),
    ]

    def fmt_value(column: str, value: object) -> str:
        if pd.isna(value):
            return "-"
        if column == "Timestamp":
            return pd.to_datetime(value).strftime("%H:%M:%S")
        if column == "RSRP_dBm":
            return f"{float(value):.1f} dBm"
        if column == "SINR_dB":
            return f"{float(value):.1f} dB"
        if column == "Download_Mbps":
            return f"{float(value):.1f} Mbps"
        return escape(str(value))

    header_html = "".join(f"<th>{label}</th>" for _, label in headers)
    rows = []
    for _, row in table_df.iterrows():
        level = escape(str(row.get("rsrp_level", "")))
        cells = []
        for column, _ in headers:
            value = fmt_value(column, row.get(column))
            if column == "quality_label":
                value = f'<span class="quality-badge quality-{level}">{value}</span>'
            cells.append(f"<td>{value}</td>")
        rows.append(f"<tr>{''.join(cells)}</tr>")

    st.markdown(
        f"""
        <div class="signal-table-wrap">
          <table class="signal-table">
            <thead><tr>{header_html}</tr></thead>
            <tbody>{''.join(rows)}</tbody>
          </table>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    inject_global_styles()
    df = get_data(str(DATA_PATH))
    render_header(df)
    controls = render_sidebar(df)

    filtered_df = apply_filters(
        df,
        bands=controls["bands"],
        devices=controls["devices"],
        rsrp_range=controls["rsrp_range"],
        sinr_range=controls["sinr_range"],
        cell_query=controls["cell_query"],
        weak_only=controls["weak_only"],
        min_download=controls["min_download"],
    )

    if filtered_df.empty:
        st.warning("当前筛选条件下没有可展示的数据，请放宽筛选范围。")
        return

    render_kpi_cards(filtered_df)

    left, center, right = st.columns([1, 3, 1], gap="medium")

    with left:
        st.markdown('<div class="panel-title">网络健康度</div>', unsafe_allow_html=True)
        kpis = compute_kpis(filtered_df)
        st.markdown(
            f"""
            <div class="health-grid">
              <div><b>{kpis['weak_ratio']:.1f}%</b><span>弱覆盖占比</span></div>
              <div><b>{kpis['data_quality']:.1f}%</b><span>数据完整度</span></div>
              <div><b>{kpis['p95_download']:.1f}</b><span>P95 下载 Mbps</span></div>
              <div><b>{kpis['excellent_ratio']:.1f}%</b><span>优质覆盖</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.plotly_chart(build_weak_coverage_bar(filtered_df), use_container_width=True, theme=None)

    with center:
        st.markdown('<div class="panel-title">三维路测作战地图</div>', unsafe_allow_html=True)
        render_quality_legend()
        tower_tab, mountain_tab, surface_tab = st.tabs(["3D 信号柱", "信号山脉", "3D 曲面热场"])
        with tower_tab:
            deck = build_deck(
                filtered_df,
                mode="tower",
                show_columns=controls["show_columns"],
                show_points=controls["show_points"],
                show_heatmap=controls["show_heatmap"],
            )
            st.pydeck_chart(deck, use_container_width=True, height=580)
        with mountain_tab:
            deck = build_deck(
                filtered_df,
                mode="mountain",
                show_columns=controls["show_columns"],
                show_points=controls["show_points"],
                show_heatmap=False,
            )
            st.pydeck_chart(deck, use_container_width=True, height=580)
        with surface_tab:
            deck = build_deck(
                filtered_df,
                mode="surface",
                show_columns=controls["show_columns"],
                show_points=controls["show_points"],
                show_heatmap=controls["show_heatmap"],
            )
            st.pydeck_chart(deck, use_container_width=True, height=580)

    with right:
        st.markdown('<div class="panel-title">频段 / 终端分析</div>', unsafe_allow_html=True)
        st.plotly_chart(build_band_distribution(filtered_df), use_container_width=True, theme=None)
        st.plotly_chart(build_device_distribution(filtered_df), use_container_width=True, theme=None)

    st.markdown('<div class="panel-title">RSRP / SINR 走势与弱覆盖明细</div>', unsafe_allow_html=True)
    trend_col, table_col = st.columns([1.45, 2.2], gap="medium")
    with trend_col:
        st.plotly_chart(build_signal_trend(filtered_df), use_container_width=True, theme=None)
    with table_col:
        render_table(filtered_df)


if __name__ == "__main__":
    main()
