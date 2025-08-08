import pandas as pd
import logging

epsilon = 10

def aggregate_daily_cost(df: pd.DataFrame) -> pd.DataFrame:
    # Aggregate total cost per date and per service
    total = df.groupby(['Date','Service']).agg({'Cost': 'sum'}).reset_index()
    service = df.groupby(['Date','Service']).agg({'Cost':'sum'}).reset_index()
    return total, service



# def detect_anomalies_rolling(df: pd.DataFrame, service: str = 'Total', window: int = 1, sigma: float = 1.5):
#     '''
#     If service == 'Total', expects df to be total per date with columns ['Date','Cost'].
#     If service != 'Total', expects service-specific df with ['Date','Service','Cost'].
#     '''
#     if service == 'Total':
#         data = df.copy()
#     else:
#         data = df[df['Service'] == service].copy()
#     data = data.sort_values('Date').reset_index(drop=True)
#     data['RollingMean'] = data['Cost'].rolling(window=window, min_periods=1).mean()
#     data['RollingStd'] = data['Cost'].rolling(window=window, min_periods=1).std().fillna(0.0)
#     data['Anomaly'] = data['Cost'] < (data['RollingMean'] + sigma * data['RollingStd'])
    
#     # Debug print
#     print(data[['Date', 'Cost', 'RollingMean', 'RollingStd', 'Anomaly']])
    
#     anomalies = data[data['Anomaly']]
#     print(f"Detected {len(anomalies)} anomalies for service={service}")
#     return anomalies

# # Sample data
# data = {
#     'Date': pd.date_range(start='2025-07-01', periods=10),
#     'Cost': [1200.5, 125.3, 130.1, 5.0, 12.0, 20000.0, 22.0, 8.0, 12700.0, 300.0]
# }
# df = pd.DataFrame(data)

# # Call the function
# anomalies = detect_anomalies_rolling(df, service='Total', window=2, sigma=2.0)
# print("\nAnomalies detected:")
# print(anomalies[['Date', 'Cost']])

def detect_anomalies_rolling(df: pd.DataFrame, service: str = 'Total', window: int = 3, sigma: float = 2.0):
    '''
    If service == 'Total', expects df to be total per date with columns ['Date','Cost'].
    If service != 'Total', expects service-specific df with ['Date','Service','Cost'].
    '''
    if service == 'Total':
        data = df.copy()
    else:
        data = df[df['Service'] == service].copy()
    data = data.sort_values('Date').reset_index(drop=True)
    data['RollingMean'] = data['Cost'].rolling(window=window, min_periods=1).mean()
    data['RollingStd'] = data['Cost'].rolling(window=window, min_periods=1).std().fillna(0.0)
    data['Anomaly'] = data['Cost'] < (data['RollingMean'] + sigma * data['RollingStd'])- epsilon
    anomalies = data[data['Anomaly']]
    logging.info(f"Detected {len(anomalies)} anomalies for service={service}")
    return anomalies
