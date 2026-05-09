from __future__ import annotations

import streamlit as st


def inject_global_styles() -> None:
    """Inject the dark command-screen visual system."""
    st.markdown(
        """
        <style>
        :root {
          --bg-main: #020817;
          --panel: rgba(5, 18, 38, 0.82);
          --card: rgba(8, 28, 58, 0.78);
          --line: rgba(0, 217, 255, 0.38);
          --cyan: #00d9ff;
          --green: #00ff8c;
          --text: #e0f2fe;
          --muted: #7dd3fc;
        }
        .stApp {
          color: var(--text);
          background:
            linear-gradient(rgba(0, 217, 255, .045) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 217, 255, .045) 1px, transparent 1px),
            radial-gradient(circle at 50% 6%, rgba(0, 217, 255, .20), transparent 30%),
            radial-gradient(circle at 82% 62%, rgba(37, 99, 235, .18), transparent 30%),
            linear-gradient(180deg, #020817 0%, #020617 100%);
          background-size: 42px 42px, 42px 42px, auto, auto, auto;
        }
        .block-container {
          max-width: 1720px;
          padding-top: .45rem;
          padding-bottom: 2rem;
        }
        header[data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        [data-testid="stDeployButton"] {
          display: none !important;
          height: 0 !important;
        }
        section[data-testid="stMain"] > div {
          padding-top: 0 !important;
        }
        [data-testid="stSidebar"] {
          background: linear-gradient(180deg, rgba(4, 14, 31, .96), rgba(2, 8, 23, .96));
          border-right: 1px solid var(--line);
        }
        [data-testid="stSidebar"] * { color: var(--text); }
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div,
        [data-baseweb="tag"],
        textarea,
        input {
          background: rgba(3, 12, 30, .82) !important;
          color: #f7fbff !important;
          border-color: rgba(0, 217, 255, .28) !important;
        }
        [data-baseweb="select"] span,
        [data-baseweb="tag"] span,
        [data-baseweb="input"] input {
          color: #f7fbff !important;
        }
        .hero-header {
          position: relative;
          padding: 18px 28px 20px;
          margin-bottom: 16px;
          text-align: center;
          border: 1px solid var(--line);
          border-radius: 8px;
          background: linear-gradient(90deg, rgba(8,28,58,.62), rgba(2,8,23,.82), rgba(8,28,58,.62));
          box-shadow: 0 0 30px rgba(0,217,255,.13), inset 0 0 36px rgba(37,99,235,.12);
          overflow: hidden;
        }
        .hero-header::after {
          content: "";
          position: absolute;
          left: 12%;
          right: 12%;
          bottom: 0;
          height: 2px;
          background: linear-gradient(90deg, transparent, var(--cyan), transparent);
          box-shadow: 0 0 18px var(--cyan);
        }
        .system-pill {
          position: absolute;
          left: 22px;
          top: 18px;
          font-size: 12px;
          color: var(--muted);
          letter-spacing: 1px;
        }
        .status-dot {
          display: inline-block;
          width: 8px;
          height: 8px;
          margin-right: 8px;
          border-radius: 50%;
          background: var(--green);
          box-shadow: 0 0 12px var(--green);
        }
        .hero-title {
          font-size: 34px;
          font-weight: 800;
          letter-spacing: 0;
          color: #f0fbff;
          text-shadow: 0 0 18px rgba(0,217,255,.55);
        }
        .hero-meta {
          display: flex;
          justify-content: center;
          gap: 22px;
          flex-wrap: wrap;
          margin-top: 8px;
          color: var(--muted);
          font-size: 13px;
        }
        .side-title, .panel-title {
          margin: 4px 0 12px;
          color: #f0fbff;
          font-weight: 760;
          font-size: 18px;
          text-shadow: 0 0 12px rgba(0,217,255,.45);
        }
        .panel-title {
          padding: 10px 14px;
          border: 1px solid var(--line);
          border-radius: 8px;
          background: linear-gradient(90deg, rgba(8,28,58,.78), rgba(2,8,23,.60));
        }
        .kpi-card, .health-grid > div {
          min-height: 112px;
          border: 1px solid var(--line);
          border-radius: 8px;
          padding: 14px 16px;
          background: linear-gradient(180deg, rgba(8,28,58,.82), rgba(2,8,23,.86));
          box-shadow: 0 0 20px rgba(0,217,255,.10), inset 0 0 22px rgba(37,99,235,.12);
        }
        .kpi-tag {
          color: var(--muted);
          font-size: 11px;
          letter-spacing: 1.2px;
        }
        .kpi-value {
          margin-top: 8px;
          font-family: "DIN Alternate", "Roboto Mono", monospace;
          font-size: 27px;
          font-weight: 800;
          color: #ffffff;
        }
        .kpi-label {
          display: flex;
          justify-content: space-between;
          color: var(--muted);
          font-size: 13px;
        }
        .kpi-label span { color: var(--green); }
        .health-grid {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 10px;
          margin-bottom: 14px;
        }
        .health-grid > div {
          min-height: 86px;
          text-align: center;
          padding: 12px 8px;
        }
        .health-grid b {
          display: block;
          color: white;
          font-size: 22px;
          font-family: "DIN Alternate", "Roboto Mono", monospace;
        }
        .health-grid span {
          color: var(--muted);
          font-size: 12px;
        }
        .legend-row {
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
          margin: -4px 0 10px;
        }
        .legend-item {
          border: 1px solid rgba(224,242,254,.22);
          border-radius: 999px;
          padding: 4px 9px;
          font-size: 12px;
          color: #02111f;
          font-weight: 700;
        }
        .legend-excellent { background: #00ff8c; }
        .legend-good { background: #7cff5f; }
        .legend-fair { background: #facc15; }
        .legend-poor { background: #fb923c; }
        .legend-bad { background: #ef4444; color: white; }
        .stTabs [data-baseweb="tab-list"] {
          gap: 8px;
          border-bottom: 1px solid rgba(0,217,255,.22);
        }
        .stTabs [data-baseweb="tab"] {
          min-height: 38px;
          padding: 8px 16px;
          border: 1px solid rgba(0,217,255,.22);
          border-bottom: none;
          border-radius: 8px 8px 0 0;
          background: rgba(5, 18, 38, .62);
          color: #bfefff;
        }
        .stTabs [aria-selected="true"] {
          color: #ffffff !important;
          background: linear-gradient(180deg, rgba(0,137,184,.40), rgba(5,18,38,.84));
          box-shadow: inset 0 1px 0 rgba(255,255,255,.12);
        }
        .stDeckGlJsonChart,
        [data-testid="stDeckGlJsonChart"],
        [data-testid="stIFrame"] {
          border: 1px solid rgba(0,217,255,.30) !important;
          background: #020817 !important;
          box-shadow: 0 0 18px rgba(0,217,255,.08) !important;
          overflow: hidden;
        }
        [data-testid="stDeckGlJsonChart"] iframe {
          background: #020817 !important;
          border: 0 !important;
        }
        .signal-table-wrap {
          height: 285px;
          overflow: auto;
          border: 1px solid rgba(0,217,255,.34);
          border-radius: 8px;
          background: linear-gradient(180deg, rgba(5,18,38,.94), rgba(2,8,23,.96));
          box-shadow: inset 0 0 24px rgba(0, 78, 130, .18), 0 0 18px rgba(0,217,255,.08);
        }
        .signal-table {
          width: 100%;
          border-collapse: collapse;
          color: #f4f8fb;
          font-size: 12px;
        }
        .signal-table thead th {
          position: sticky;
          top: 0;
          z-index: 1;
          padding: 9px 10px;
          color: #ffffff;
          font-weight: 760;
          text-align: left;
          background: linear-gradient(180deg, #0a2a4b, #061b32);
          border-bottom: 1px solid rgba(0,217,255,.36);
          white-space: nowrap;
        }
        .signal-table tbody td {
          padding: 8px 10px;
          color: #e9f2f7;
          border-bottom: 1px solid rgba(125,211,252,.10);
          white-space: nowrap;
        }
        .signal-table tbody tr:nth-child(even) {
          background: rgba(10, 42, 75, .28);
        }
        .signal-table tbody tr:hover {
          background: rgba(0, 137, 184, .22);
        }
        .quality-badge {
          display: inline-block;
          min-width: 38px;
          padding: 2px 7px;
          border-radius: 999px;
          color: #03111f;
          font-weight: 800;
          text-align: center;
        }
        .quality-excellent { background: #00ff8c; }
        .quality-good { background: #98ff61; }
        .quality-fair { background: #facc15; }
        .quality-poor { background: #fb923c; color: #fff7ed; }
        .quality-bad { background: #ef4444; color: #fff; }
        div[data-testid="stMetric"],
        div[data-testid="stDataFrame"],
        .stPlotlyChart,
        iframe {
          border-radius: 8px;
        }
        div[data-testid="stDataFrame"],
        .stPlotlyChart {
          border: 1px solid var(--line);
          background: rgba(3, 12, 30, .58);
          box-shadow: 0 0 20px rgba(0,217,255,.08);
        }
        h1, h2, h3, h4, p, label, span { color: var(--text); }
        .stSlider [data-baseweb="slider"] > div { color: var(--cyan); }
        button[kind="secondary"], button[kind="primary"] {
          border-radius: 8px;
        }
        @media (max-width: 900px) {
          .system-pill { position: static; margin-bottom: 8px; }
          .hero-title { font-size: 25px; }
          .kpi-value { font-size: 22px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
