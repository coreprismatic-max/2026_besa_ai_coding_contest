from pathlib import Path

import pandas as pd

from src.data_loader import load_signal_data
from src.filters import apply_filters
from src.metrics import compute_kpis
from src.preprocess import classify_rsrp, preprocess_signal_data


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "signal_samples.csv"


def test_load_signal_data_has_required_columns():
    df = load_signal_data(DATA_PATH)
    assert {"Latitude", "Longitude", "Band", "RSRP_dBm", "SINR_dB"}.issubset(df.columns)


def test_rsrp_quality_mapping():
    assert classify_rsrp(-75) == "excellent"
    assert classify_rsrp(-95) == "good"
    assert classify_rsrp(-105) == "fair"
    assert classify_rsrp(-115) == "poor"
    assert classify_rsrp(-130) == "bad"


def test_preprocess_adds_dashboard_fields():
    df = preprocess_signal_data(load_signal_data(DATA_PATH))
    expected = {"Device_Type", "Upload_Mbps", "rsrp_color", "height", "signal_score", "quality_label"}
    assert expected.issubset(df.columns)
    assert df["Latitude"].notna().all()
    assert df["height"].min() > 0


def test_apply_filters_by_band_and_rsrp():
    df = preprocess_signal_data(load_signal_data(DATA_PATH))
    filtered = apply_filters(
        df,
        bands=["n78"],
        devices=None,
        rsrp_range=(-100, -80),
        sinr_range=(-10, 40),
    )
    assert not filtered.empty
    assert set(filtered["Band"]) == {"n78"}
    assert filtered["RSRP_dBm"].between(-100, -80).all()


def test_compute_kpis_returns_expected_keys():
    df = preprocess_signal_data(
        pd.DataFrame(
            {
                "Latitude": [31.2, 31.3],
                "Longitude": [121.4, 121.5],
                "CellID": [1001, 1002],
                "Band": ["n78", "n41"],
                "RSRP_dBm": [-79, -112],
                "SINR_dB": [20, 5],
                "Download_Mbps": [600, 120],
                "Device_Type": ["Smartphone", "CPE"],
            }
        )
    )
    kpis = compute_kpis(df)
    assert kpis["sample_count"] == 2
    assert kpis["active_cells"] == 2
    assert kpis["weak_ratio"] == 50.0
