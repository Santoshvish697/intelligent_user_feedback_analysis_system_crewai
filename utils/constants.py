# constants.py
from pathlib import Path
from datetime import datetime

#Constants
PROJECT_ROOT = Path.cwd()
DATA_INPUT_PATH = PROJECT_ROOT / "data" / "input"
DATA_OUTPUT_PATH = PROJECT_ROOT / "data" / "output"

# Ensure directories exist
DATA_INPUT_PATH.mkdir(parents=True, exist_ok=True)
DATA_OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# File paths
SUPPORT_EMAILS_FILE = DATA_INPUT_PATH / "support_emails.csv"
APP_REVIEWS_FILE = DATA_INPUT_PATH / "app_store_reviews.csv"
EXPECTED_CLASSIFICATIONS_FILE = DATA_INPUT_PATH / "expected_classifications.csv"


# Output files
GENERATED_TICKETS_FILE = DATA_OUTPUT_PATH / "generated_tickets.csv"
METRICS_FILE = DATA_OUTPUT_PATH / "metrics.csv"
PROCESSING_LOG_FILE = DATA_OUTPUT_PATH / "processing_log.csv"

# Utility timestamp string
def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")