from typing import Dict, List
import os
from pathlib import Path

class Config:
    # Paths
    PROJECT_ROOT = Path(__file__).parent.parent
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
    
    # Classification thresholds
    CLASSIFICATION_THRESHOLDS = {
        "bug_confidence": 0.7,
        "feature_confidence": 0.6,
        "spam_confidence": 0.8,
        "critical_keywords": ["crash", "data loss", "security", "payment"],
        "high_priority_keywords": ["login", "sync", "error", "broken"]
    }
    
    # Priority mapping
    PRIORITY_MAPPING = {
        "critical": 4,
        "high": 3,
        "medium": 2,
        "low": 1
    }
    
    # Category mapping
    CATEGORIES = ["Bug", "Feature Request", "Praise", "Complaint", "Spam"]
    PRIORITIES = ["Critical", "High", "Medium", "Low"]
    
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

config = Config()