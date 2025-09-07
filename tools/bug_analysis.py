from crewai.tools import BaseTool, tool
import pandas as pd
import os
from utils.constants import (
    DATA_OUTPUT_PATH, METRICS_FILE, PROCESSING_LOG_FILE, GENERATED_TICKETS_FILE, EXPECTED_CLASSIFICATIONS_FILE, now_str
)

@tool("bug_analysis")
def bug_analysis_tool() -> str:
    """
    Analyzes only Bug-related feedback.
    Extracts steps to reproduce, platform info, and assigns severity assessment.
    """
    df = pd.read_csv(f"{DATA_OUTPUT_PATH}/classifications_output.csv")
    bug_df = df[df["predicted_category"] == "Bug"].copy()

    def extract_steps(text):
        text = str(text).lower()
        if "steps" in text:
            return "Steps mentioned"
        return "Not provided"

    def extract_platform(text):
        text = str(text).lower()
        if "android" in text:
            return "Android"
        elif "ios" in text:
            return "iOS"
        elif "windows" in text:
            return "Windows"
        elif "mac" in text:
            return "Mac"
        return "Unknown"

    def assess_severity(priority):
        if priority == "Critical":
            return "High"
        elif priority == "High":
            return "Medium"
        else:
            return "Low"

    bug_df["steps_to_reproduce"] = bug_df["content"].apply(extract_steps)
    bug_df["platform_info"] = bug_df["content"].apply(extract_platform)
    bug_df["severity"] = bug_df["predicted_priority"].apply(assess_severity)
    
    bug_analysis_path= f"{DATA_OUTPUT_PATH}/bug_analysis_output.csv"
    bug_df.to_csv(bug_analysis_path,index=False)

    return f"✅Bug Analyzed successfully and stored in {bug_analysis_path}!"