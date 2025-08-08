import pandas as pd
from src.data_cleaner import clean_data

def test_clean_data_removes_na():
    df = pd.DataFrame({'Date': ['2025-08-01', None], 'Service': ['EC2','S3'], 'Cost': [10.0, None]})
    cleaned = clean_data(df)
    assert cleaned.isnull().sum().sum() == 0
    assert len(cleaned) == 1

def test_clean_data_coerce_cost():
    df = pd.DataFrame({'Date': ['2025-08-01'], 'Service': ['EC2'], 'Cost': ['12.5']})
    cleaned = clean_data(df)
    assert cleaned.iloc[0]['Cost'] == 12.5