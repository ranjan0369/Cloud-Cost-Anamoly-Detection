import pandas as pd
import logging

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Basic cleaning pipeline: drop NA, coerce cost to numeric, fill service names
    df = df.copy()
    # Drop rows where Date is missing
    df = df.dropna(subset=['Date'])
    # Coerce Cost to numeric
    df['Cost'] = pd.to_numeric(df['Cost'], errors='coerce')
    # Drop rows with NaN cost
    df = df.dropna(subset=['Cost'])
    # Standardize Service names (strip)
    df['Service'] = df['Service'].astype(str).str.strip().replace('', 'Unknown')
    # Sort by date
    df = df.sort_values('Date').reset_index(drop=True)
    logging.info(f"Cleaned data: {len(df)} rows remain after cleaning")
    return df