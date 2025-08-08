import pandas as pd
from src.analyzer import detect_anomalies_rolling

def test_detect_anomalies_no_spike():
    df = pd.DataFrame({
        'Date': pd.date_range(start='2025-01-01', periods=5, freq='D'),
        'Cost': [10,11,9,10,12]
    })
    anomalies = detect_anomalies_rolling(df, service='Total', window=3, sigma=2.0)
    assert anomalies.empty

def test_detect_anomalies_with_spike():
    df = pd.DataFrame({
        'Date': pd.date_range(start='2025-01-01', periods=6, freq='D'),
        'Cost': [10,11,9,10,12,100]
    })
    anomalies = detect_anomalies_rolling(df, service='Total', window=3, sigma=1.5)
    assert not anomalies.empty
