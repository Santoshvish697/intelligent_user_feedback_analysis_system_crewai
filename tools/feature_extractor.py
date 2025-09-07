from crewai.tools import BaseTool, tool
import pandas as pd
import os
from utils.constants import (
    DATA_OUTPUT_PATH, METRICS_FILE, PROCESSING_LOG_FILE, GENERATED_TICKETS_FILE, EXPECTED_CLASSIFICATIONS_FILE, now_str
)


@tool("feature_extractor")
def feature_extractor_tool() -> str:
    """
    Analyzes only Bug-related feedback.
    Extracts steps to reproduce, platform info, and assigns severity assessment.
    """
    df = pd.read_csv(f"{DATA_OUTPUT_PATH}/classifications_output.csv")
    
    feature_df = df[df["predicted_category"] == "Feature Request"].copy()
    
    def estimate_demand(text):
        text_lower = text.lower()
        if "must have" in text_lower or "urgent" in text_lower or "critical" or "money":
            return "High"
        elif "would be nice" in text_lower or "improvement" in text_lower:
            return "Medium"
        else:
            return "Low"
        
    feature_df["demand_level"] = feature_df["content"].apply(estimate_demand)
    feature_file_path = f"{DATA_OUTPUT_PATH}/feature_classification.csv"
    feature_df.to_csv(feature_file_path, index = False)
    return f"✅Bug Analyzed successfully and stored in {feature_file_path}!"