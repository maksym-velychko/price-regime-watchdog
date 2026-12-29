import pandas as pd


def detect_regime_changing(
    df: pd.DataFrame,
    window: int = 3,
    threshold: float = 0.15,
) -> pd.DataFrame:
    result = df.copy()
    result["is_regime_changed"] = False

    valid = result[result["is_valid_price"] & result["cleaned_price"].notna()].sort_values(
        by=["sku_id", "ts"]
    )

    for _, group in valid.groupby("sku_id", sort=False):
        prices = group["cleaned_price"]

        curr = prices.rolling(window=window).median()
        prev = prices.rolling(window=window).median().shift(window)

        changed = (curr - prev).abs() / prev >= threshold
        changed = changed.fillna(False)

        result.loc[group.index, "is_regime_changed"] = changed.to_numpy(dtype=bool)

    return result
