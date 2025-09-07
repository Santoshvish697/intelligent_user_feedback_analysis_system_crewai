import pandas as pd
import logging
from datetime import datetime
from typing import Dict, List, Any
import json

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('processing.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def load_csv_safely(file_path: str) -> pd.DataFrame:
    """Load CSV file with error handling"""
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        logging.error(f"Error loading CSV file {file_path}: {str(e)}")
        return pd.DataFrame()

def save_csv_safely(df: pd.DataFrame, file_path: str) -> bool:
    """Save DataFrame to CSV with error handling"""
    try:
        df.to_csv(file_path, index=False)
        return True
    except Exception as e:
        logging.error(f"Error saving CSV file {file_path}: {str(e)}")
        return False

def calculate_metrics(results: List[Dict]) -> Dict[str, Any]:
    """Calculate processing metrics"""
    if not results:
        return {}
    
    df = pd.DataFrame(results)
    
    metrics = {
        "total_processed": len(df),
        "category_distribution": df['category'].value_counts().to_dict(),
        "priority_distribution": df['priority'].value_counts().to_dict(),
        "source_type_distribution": df['source_type'].value_counts().to_dict(),
        "processing_time": datetime.now().isoformat(),
        "accuracy_metrics": {
            "bugs_identified": len(df[df['category'] == 'Bug']),
            "features_identified": len(df[df['category'] == 'Feature Request']),
            "spam_identified": len(df[df['category'] == 'Spam'])
        }
    }
    
    return metrics