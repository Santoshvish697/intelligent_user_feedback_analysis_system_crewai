import os
import streamlit as st
import pandas as pd
import os
from crewai import Agent, Task, Crew, Process, LLM
from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from pathlib import Path
from crewai.tools import BaseTool
from utils.constants import (DATA_INPUT_PATH, DATA_OUTPUT_PATH, SUPPORT_EMAILS_FILE, APP_REVIEWS_FILE, EXPECTED_CLASSIFICATIONS_FILE, GENERATED_TICKETS_FILE, METRICS_FILE, PROCESSING_LOG_FILE)
from agents import feedback_classifier_agent, bug_analysis_agent, feature_extractor_agent, ticket_creator_agent, quality_critic_agent
from tasks import classify_task, bug_analysis_task, feature_extractor_task, ticket_creator_task, critic_task
from csv_logger import log_to_csv
# Classification thresholds
CLASSIFICATION_THRESHOLDS = {
    "bug_confidence": 0.7,
    "feature_confidence": 0.6,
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

llm = LLM(model = "gpt-4.1-nano", api_key = os.environ["OPENAI_API_KEY"])

#Define Tools
class CSVReaderTool(BaseTool):
    name: str = "CSV Reader and Merger"
    description: str = (
        "Reads app reviews and support emails CSVs, merges them, "
        "stores as one CSV, and can also read back the combined file "
        "as a concatenated pandas dataframe."
    )
    
    def _run(self, query: str = None) -> str:
        try:
            if query and query.lower() == "read_combined":
                # Read the already merged file
                combined_df = pd.read_csv(f"{DATA_OUTPUT_PATH}/combined.csv")
                return combined_df
            
            reviews_df = pd.read_csv(APP_REVIEWS_FILE)
            emails_df = pd.read_csv(SUPPORT_EMAILS_FILE)
            merged_data = []
            # Add reviews
            for _, row in reviews_df.iterrows():
                merged_data.append({
                    "source_id": row["review_id"],
                    "source_type": "app_store_review",
                    "content": row["review_text"],
                    "platform": row.get("platform"),
                    "rating": row.get("rating"),
                    "user_name": row.get("user_name"),
                    "date": row.get("date"),
                    "app_version": row.get("app_version")
                })

            # Add emails
            for _, row in emails_df.iterrows():
                merged_data.append({
                    "source_id": row["email_id"],
                    "source_type": "support_email",
                    "content": f"Subject: {row['subject']} | Body: {row['body']}",
                    "priority": row.get("priority"),
                    "sender_email": row.get("sender_email"),
                    "timestamp": row.get("timestamp")
                })
                merged_df = pd.DataFrame(merged_data)
                merged_df.to_csv(f"{DATA_OUTPUT_PATH}/combined.csv", index=False)
            
            log_to_csv(
                agent_name="CSV Reader Agent",
                task_name="Read and merge 2 CSV files into 1 Dataframe",
                input_data="",
                output_data=f"Saved to {DATA_OUTPUT_PATH}/combined.csv"
            )
            
            return merged_df
        except Exception as e:
            return f"❌ Error: {str(e)}"

# 1. CSV Reader Agent        
csv_reader_agent = Agent(
        role = 'CSV Reader Agent',
        goal = 'Read and merge feedback from 2 CSV files into a single pandas dataframe',
        backstory = 'You specialize in loading and parsing the CSV files into a structured format for procesing',
        verbose = True,
        allow_delegation = False, 
        tools = [CSVReaderTool()]
    )

merge_task = Task(
        description=f"Merge app reviews and support emails into 1 CSV file",
        agent=csv_reader_agent,
         expected_output="A CSV file saved at DATA_OUTPUT_PATH containing merged reviews and support emails."
)

read_task = Task(
    description="Read the combined CSV file and return dataframe shape",
    agent = csv_reader_agent,
    expected_output="Shape of dataframe or confirmation of successful load."
)


crew = Crew(
    agents=[csv_reader_agent,feedback_classifier_agent, bug_analysis_agent, feature_extractor_agent, ticket_creator_agent, quality_critic_agent],
    tasks = [merge_task,read_task,classify_task, bug_analysis_task, feature_extractor_task, ticket_creator_task, critic_task],
    process = Process.sequential,
    verbose=True
)

result = crew.kickoff(inputs={
    "bug_threshold" : 0.5,
    "feature_threshold" : 0.5
})
print(result)