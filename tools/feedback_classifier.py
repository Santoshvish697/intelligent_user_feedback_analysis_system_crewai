import re
import pandas as pd
from typing import Dict, Optional, List
from pydantic import BaseModel
from crewai.tools import BaseTool
from utils.constants import (
    DATA_OUTPUT_PATH, METRICS_FILE, PROCESSING_LOG_FILE, GENERATED_TICKETS_FILE, EXPECTED_CLASSIFICATIONS_FILE, now_str
)
import os
from crewai.tools import tool
from csv_logger import log_to_csv

@tool("feedback_classifier")
def feedback_classifier(bug_threshold: float, feature_threshold : float) -> str:
    """
    Classify feedback into categories and priorities from the combined CSV file.
    Saves the output as classified_feedback.csv and computes accuracy metrics against expected classifications if provided.
    """
    input_csv_path = f"{DATA_OUTPUT_PATH}/combined.csv"
    expected_csv_path = os.path.join(EXPECTED_CLASSIFICATIONS_FILE)
    df=pd.read_csv(input_csv_path)
    
  # --- Dummy classification rules ---
    def classify_category(text):
        text = str(text).lower()
        
        bug_score = 0.0
        feature_score = 0.0
        
        if any(word in text for word in ["error", "crash", "bug", "issue", "problem"]):
            bug_score = 0.9
        elif any(word in text for word in ["feature", "request", "improvement", "add", "support"]):
            feature_score = 0.8
        
        if bug_score >= bug_threshold:
            return "Bug"
        elif feature_score >= feature_threshold:
            return "Feature Request"
        elif any(word in text for word in ["love", "great", "excellent", "good job", "awesome"]):
            return "Praise"
        elif any(word in text for word in ["complain", "bad", "worst", "not happy", "angry"]):
            return "Complaint"
        elif any(word in text for word in ["spam", "unsubscribe", "buy now", "click here"]):
            return "Spam"
        else:
            return "Complaint"  # default fallback

    def classify_priority(text):
        if "crash" in str(text).lower():
            return "Critical"
        elif "error" in str(text).lower():
            return "High"
        else:
            return "Medium"

    df["predicted_category"] = df["content"].apply(classify_category)
    df["predicted_priority"] = df["content"].apply(classify_priority)

    classified_path = f"{DATA_OUTPUT_PATH}/classifications_output.csv"
    df.to_csv(classified_path,index=False)

    # --- Optional: compare with expected classifications ---
    if expected_csv_path and os.path.exists(expected_csv_path):
        expected_df = pd.read_csv(expected_csv_path)
        merged = df.merge(expected_df, on=["source_id","source_type"], suffixes=("_predicted", "_expected"))
        print("---Merged DF ----\n",merged.info())
        cat_acc = (merged["predicted_category"] == merged["category"]).mean()
        pri_acc = (merged["predicted_priority"] == merged["priority_expected"]).mean()

        metrics = {
            "category_accuracy": round(cat_acc, 2),
            "priority_accuracy": round(pri_acc, 2)
        }

        metrics_path = f"{DATA_OUTPUT_PATH}/metrics.csv"
        pd.DataFrame([metrics]).to_csv(metrics_path, index=False)
        
        log_to_csv(
        agent_name="Feedback Classifier Agent",
        task_name="Classifies user feedback",
        input_data= {"bug_threshold": bug_threshold, "feature_threshold": feature_threshold},
        output_data=f"Classification complete. Output saved to {classified_path}")
    
        return str(metrics)    
    return f"✅ Classification complete. Output saved to {classified_path}"