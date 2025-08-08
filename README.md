# Cloud Cost Analyzer

This project demonstrates a small, well-structured Python codebase that:
- Loads AWS-like billing CSV data
- Cleans and preprocesses the data using **pandas**
- Performs simple anomaly detection using rolling statistics
- Produces heuristic-based recommendations for potential cost optimizations
- Includes logging, exception handling, and **pytest** unit tests

## Files of Interest
- `src/data_loader.py` – Loads CSV data safely
- `src/data_cleaner.py` – Cleaning pipeline (drop NAs, coerce types)
- `src/analyzer.py` – Aggregation + rolling-window anomaly detection
- `src/recommender.py` – Simple heuristic recommendations for anomalies
- `src/utils.py` – Logging setup and helpers
- `tests/` – Pytest unit tests for core functions
- `data/aws_billing_sample.csv` – Synthetic sample billing data for demo

## How to Run (Locally)
1. Install dependencies:  
   ```bash
   pip install pandas pytest
2. Run the analysis
    ```bash
    python -m src.main --file data/aws_billing_sample.csv
3. Run tests
    ```bash
    pytest -q