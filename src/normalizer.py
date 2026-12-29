import numpy as np
import pandas as pd

from playground import make_sample_df

def normalize_price_record(df: pd.DataFrame, fx_rate: float = 45) -> pd.DataFrame:
    """
    Normalize the price record in the given DataFrame.
    Args:
        df (pd.DataFrame): Input DataFrame containing price records.
        fx_rate (float): Foreign exchange rate for USD to UAH conversion. Default is 45.
    Returns:
        pd.DataFrame: DataFrame with normalized price records, including cleaned prices, currency, validity, and exchange rate used.
    """
    cleaned_df = df.copy()

    cleaned_df["currency"] = "UAH"

    # Identify USD prices based on the presence of the dollar sign ($) in the raw_price column
    cleaned_df.loc[cleaned_df["raw_price"].astype(str).str.contains(r'\$', regex=True), "currency"] = "USD"

    cleaned_df["cleaned_price"] = cleaned_df["raw_price"]
    cleaned_df.loc[(cleaned_df["raw_price"] == "0") | (cleaned_df["raw_price"] == "blocked"), "cleaned_price"] = np.nan

    # Remove non-numeric characters from the cleaned_price column, keeping only digits, decimal points, and negative signs
    cleaned_df["cleaned_price"] = (
        cleaned_df["cleaned_price"]
        .astype(str)
        .str.replace(r'[^\d.-]', "", regex=True)
    )

    cleaned_df["cleaned_price"] = (
        pd.to_numeric(cleaned_df["cleaned_price"], errors="coerce")
        .round()
        .astype("Int64")
    )

    cleaned_df.loc[cleaned_df["currency"] == "USD", "cleaned_price"] = cleaned_df["cleaned_price"] * fx_rate
    cleaned_df.loc[(cleaned_df["raw_price"] == "0") | (cleaned_df["raw_price"] == "blocked"), "currency"] = np.nan
    
    cleaned_df["is_valid_price"] = cleaned_df["cleaned_price"].notna()
    cleaned_df["fx_rate_used"] = np.where(cleaned_df["currency"] == "USD", fx_rate, 1)

    return cleaned_df

dataframe = make_sample_df()
cleaned_dataframe = normalize_price_record(dataframe)
