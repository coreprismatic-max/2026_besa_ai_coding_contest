from __future__ import annotations

import plotly.graph_objects as go
import pandas as pd


CYBER_COLORS = ["#00d9ff", "#00ff8c", "#facc15", "#fb923c", "#8b5cf6", "#ef4444"]
TEXT_MAIN = "#f7fbff"
TEXT_MUTED = "#d6e4ef"
PIE_HOLE = 0.58
PIE_HEIGHT = 318


def _base_layout(
    fig: go.Figure,
    height: int = 250,
    pie: bool = False,
    margin_updates: dict[str, int] | None = None,
) -> go.Figure:
    margin = {"l": 18, "r": 18, "t": 34, "b": 18}
    legend = {
        "orientation": "h",
        "yanchor": "bottom",
        "y": -0.22,
        "xanchor": "center",
        "x": 0.5,
        "font": {"color": TEXT_MUTED, "size": 12},
    }
    if pie:
        margin = {"l": 12, "r": 12, "t": 56, "b": 52}
        legend = {
            "orientation": "h",
            "yanchor": "top",
            "y": -0.025,
            "xanchor": "center",
            "x": 0.5,
            "font": {"color": TEXT_MUTED, "size": 12},
            "tracegroupgap": 8,
        }
    if margin_updates:
        margin.update(margin_updates)

    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": TEXT_MAIN, "family": "Inter, Microsoft YaHei, sans-serif", "size": 13},
        margin=margin,
        legend=legend,
        title={"font": {"color": TEXT_MAIN, "size": 16}, "y": 0.96, "x": 0.02, "xanchor": "left"},
    )
    fig.update_xaxes(color=TEXT_MUTED, title_font={"color": TEXT_MUTED}, tickfont={"color": TEXT_MUTED})
    fig.update_yaxes(color=TEXT_MUTED, title_font={"color": TEXT_MUTED}, tickfont={"color": TEXT_MUTED})
    return fig


def _style_pie(fig: go.Figure) -> go.Figure:
    fig.update_traces(
        textfont={"color": TEXT_MAIN, "size": 13},
        insidetextfont={"color": "#f7fbff", "size": 13},
        outsidetextfont={"color": TEXT_MAIN, "size": 13},
        domain={"x": [0.01, 0.99], "y": [0.20, 0.94]},
        hoverlabel={
            "bgcolor": "rgba(3, 12, 30, .96)",
            "bordercolor": "rgba(0, 217, 255, .45)",
            "font": {"color": TEXT_MAIN},
        },
        marker={"line": {"color": "rgba(224, 242, 254, .36)", "width": 1}},
    )
    return fig


def build_band_distribution(df: pd.DataFrame) -> go.Figure:
    counts = df["Band"].value_counts().sort_index()
    fig = go.Figure(
        data=[
            go.Pie(
                labels=counts.index,
                values=counts.values,
                hole=PIE_HOLE,
                marker={"colors": CYBER_COLORS},
                textinfo="percent",
                textposition="inside",
                sort=False,
            )
        ]
    )
    fig.update_layout(title="频段资源分布")
    return _base_layout(_style_pie(fig), height=PIE_HEIGHT, pie=True)


def build_device_distribution(df: pd.DataFrame) -> go.Figure:
    counts = df["Device_Type"].value_counts()
    fig = go.Figure(
        data=[
            go.Pie(
                labels=counts.index,
                values=counts.values,
                hole=PIE_HOLE,
                marker={"colors": CYBER_COLORS[1:] + CYBER_COLORS[:1]},
                textinfo="percent",
                textposition="inside",
                sort=False,
            )
        ]
    )
    fig.update_layout(title="终端类型占比")
    return _base_layout(_style_pie(fig), height=PIE_HEIGHT, pie=True)


def build_signal_trend(df: pd.DataFrame) -> go.Figure:
    trend = df.sort_values("Timestamp").copy()
    if pd.api.types.is_datetime64_any_dtype(trend["Timestamp"]):
        trend = (
            trend.set_index("Timestamp")[["RSRP_dBm", "SINR_dB"]]
            .resample("20min")
            .mean()
            .dropna()
            .reset_index()
        )
        x_values = trend["Timestamp"]
    else:
        trend["bucket"] = trend.index // 25
        trend = trend.groupby("bucket")[["RSRP_dBm", "SINR_dB"]].mean().reset_index()
        x_values = trend["bucket"]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=trend["RSRP_dBm"],
            name="RSRP",
            mode="lines",
            line={"color": "#00d9ff", "width": 3},
            fill="tozeroy",
            fillcolor="rgba(0, 217, 255, .08)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=trend["SINR_dB"],
            name="SINR",
            mode="lines",
            yaxis="y2",
            line={"color": "#00ff8c", "width": 3},
        )
    )
    fig.update_layout(
        title="信号质量走势",
        showlegend=False,
        yaxis={"title": "", "gridcolor": "rgba(125,211,252,.13)", "automargin": True},
        yaxis2={
            "title": "",
            "overlaying": "y",
            "side": "right",
            "gridcolor": "rgba(0,0,0,0)",
            "automargin": True,
        },
        annotations=[
            {
                "text": "RSRP dBm",
                "xref": "paper",
                "yref": "paper",
                "x": 0,
                "y": -0.18,
                "showarrow": False,
                "xanchor": "left",
                "font": {"color": "#00d9ff", "size": 12},
            },
            {
                "text": "SINR dB",
                "xref": "paper",
                "yref": "paper",
                "x": 1,
                "y": -0.18,
                "showarrow": False,
                "xanchor": "right",
                "font": {"color": "#00ff8c", "size": 12},
            },
        ],
    )
    return _base_layout(fig, height=310, margin_updates={"b": 48, "l": 48, "r": 48})


def build_weak_coverage_bar(df: pd.DataFrame) -> go.Figure:
    quality_order = ["优秀", "良好", "一般", "较差", "极差"]
    counts = df["quality_label"].value_counts().reindex(quality_order, fill_value=0)
    fig = go.Figure(
        data=[
            go.Bar(
                x=counts.values,
                y=counts.index,
                orientation="h",
                marker={
                    "color": ["#00ff8c", "#7cff5f", "#facc15", "#fb923c", "#ef4444"],
                    "line": {"color": "rgba(224,242,254,.35)", "width": 1},
                },
            )
        ]
    )
    fig.update_layout(
        title="覆盖等级分布",
        xaxis={"gridcolor": "rgba(125,211,252,.12)", "automargin": True},
        yaxis={
            "gridcolor": "rgba(0,0,0,0)",
            "automargin": True,
            "tickfont": {"color": TEXT_MAIN, "size": 12},
            "ticks": "",
        },
        showlegend=False,
    )
    return _base_layout(fig, height=305, margin_updates={"l": 64, "r": 12})
