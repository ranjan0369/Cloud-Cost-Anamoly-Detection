import pandas as pd
import logging

def load_data(file_path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(file_path, parse_dates=['Date'])
        logging.info(f"Loaded data from {file_path}, {len(df)} rows")
        return df
    except FileNotFoundError:
        logging.error(f"File not found: {file_path}")
        raise
    except pd.errors.EmptyDataError:
        logging.error(f"No data in file: {file_path}")
        raise