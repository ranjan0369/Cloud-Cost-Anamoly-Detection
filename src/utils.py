import logging
from typing import List
def setup_logging(logfile: str = 'cloud_cost_analyzer.log'):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename=logfile,
        filemode="w"
    )
    # Also log to console
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    console.setFormatter(formatter)
    logging.getLogger().addHandler(console)

def top_n(series, n=5):
    return series.sort_values(ascending=False).head(n)