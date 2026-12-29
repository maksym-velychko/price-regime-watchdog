import pandas as pd

from normalizer import normalize_price_record


def _sample_df() -> pd.DataFrame:
    df = pd.DataFrame(
        [
            {
                "sku_id": "A1",
                "ts": "2026-12-27 08:00",
                "raw_price": "1 499 грн",
                "is_promo": False,
                "stock_status": "in_stock",
            },
            {
                "sku_id": "A1",
                "ts": "2026-12-27 10:00",
                "raw_price": "0",
                "is_promo": True,
                "stock_status": "out_of_stock",
            },
            {
                "sku_id": "A1",
                "ts": "2026-12-27 11:00",
                "raw_price": "$36.00",
                "is_promo": True,
                "stock_status": "in_stock",
            },
            {
                "sku_id": "A1",
                "ts": "2026-12-27 12:00",
                "raw_price": "blocked",
                "is_promo": False,
                "stock_status": "unknown",
            },
        ]
    )
    df["ts"] = pd.to_datetime(df["ts"])
    return df


def test_normalize_uah_and_usd_prices():
    result = normalize_price_record(_sample_df(), fx_rate=45)

    assert result.loc[0, "cleaned_price"] == 1499
    assert result.loc[0, "currency"] == "UAH"
    assert bool(result.loc[0, "is_valid_price"]) is True
    assert result.loc[0, "fx_rate_used"] == 1

    assert result.loc[2, "cleaned_price"] == 36 * 45
    assert result.loc[2, "currency"] == "USD"
    assert result.loc[2, "fx_rate_used"] == 45.0


def test_marks_zero_and_blocked_as_invalid():
    result = normalize_price_record(_sample_df(), fx_rate=45.0)

    for idx in (1, 3):
        assert pd.isna(result.loc[idx, "cleaned_price"])
        assert pd.isna(result.loc[idx, "currency"])
        assert bool(result.loc[idx, "is_valid_price"]) is False


def test_does_not_mutate_input_dataframe():
    raw = _sample_df()
    snapshot = raw.copy(deep=True)

    normalize_price_record(raw, fx_rate=45.0)

    pd.testing.assert_frame_equal(raw, snapshot)
