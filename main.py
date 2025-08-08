import argparse
import logging
from src.utils import setup_logging
from src.data_loader import load_data
from src.data_cleaner import clean_data
from src.analyzer import aggregate_daily_cost, detect_anomalies_rolling
from src.recommender import recommend_actions

def run(file_path):
    setup_logging()
    try:
        df = load_data(file_path)
        df = clean_data(df)
        total, service = aggregate_daily_cost(df)
        print("=== Total cost per day ===")
        print(total)
        anomalies_total = detect_anomalies_rolling(total, service='Total', window=3, sigma=2.0)
        if not anomalies_total.empty:
            print('\n=== Anomalies (Total) ===')
            for _, r in anomalies_total.iterrows():
                print(f"Date: {r['Date'].date()}, Cost: {r['Cost']}, Mean: {r['RollingMean']:.2f}")
        else:
            print('No total-cost anomalies detected.')
        # Detect anomalies per-service
        services = df['Service'].unique()
        for svc in services:
            anomalies = detect_anomalies_rolling(df, service=svc, window=3, sigma=1.5)
            if not anomalies.empty:
                print(f"\n=== Anomalies for service: {svc} ===")
                for _, r in anomalies.iterrows():
                    recs = recommend_actions(r)
                    print(f"Date: {r['Date'].date()}, Service: {r['Service']}, Cost: {r['Cost']:.2f}, Recommendation: {recs[0]}")
    except Exception as e:
        logging.exception('Failed to run analysis')
        raise

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', required=True, help='Path to billing CSV')
    args = parser.parse_args()
    logging.info(f"Starting analysis for file: {args.file}")
    run(args.file)
