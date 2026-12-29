import pandas as pd

from regime_detector import detect_regime_changing


def test_regime_detector_keeps_input_and_handles_edge_cases():
    df = pd.DataFrame(
        [
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 08:00"),
                "cleaned_price": 100.0,
                "is_valid_price": True,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 09:00"),
                "cleaned_price": 101.0,
                "is_valid_price": True,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 10:00"),
                "cleaned_price": pd.NA,
                "is_valid_price": False,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 11:00"),
                "cleaned_price": 99.0,
                "is_valid_price": True,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 12:00"),
                "cleaned_price": 150.0,
                "is_valid_price": True,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 13:00"),
                "cleaned_price": 152.0,
                "is_valid_price": True,
            },
            {
                "sku_id": "A1",
                "ts": pd.Timestamp("2026-12-27 14:00"),
                "cleaned_price": 151.0,
                "is_valid_price": True,
            },
        ]
    )
    snapshot = df.copy(deep=True)

    out = detect_regime_changing(df, window=3, threshold=0.15)

    pd.testing.assert_frame_equal(df, snapshot)
    assert "is_regime_changed" in out.columns
    assert out["is_regime_changed"].dtype == bool
    assert bool(out["is_regime_changed"].iloc[-1]) is True
