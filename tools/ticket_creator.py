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
import uuid
from datetime import datetime

@tool("ticket_creator_tool")
def ticket_creator_tool() -> str:
    """
    Generate structure tickets for only Bugs and Feature Requests
    """
    tickets = []    
    ticket_counter = 1
    
    ticket_file_path = f"{DATA_OUTPUT_PATH}/generated_tickets.csv"
    
    if os.path.exists(ticket_file_path):
        existing_df = pd.read_csv(ticket_file_path)
        if "ticket_id" in existing_df.columns and not existing_df.empty:
            existing_ids = existing_df["ticket_id"].str.extract(r"TCKT-(\d+)")
            max_id = existing_ids.dropna().astype(int).max().values[0]
            ticket_counter = max_id+1
        else:
            ticket_counter = 1
    else:
        ticket_counter = 1
    
    timestamp_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    bug_df = pd.read_csv(f"{DATA_OUTPUT_PATH}/bug_analysis_output.csv")
    feature_df = pd.read_csv(f"{DATA_OUTPUT_PATH}/feature_classification.csv")

    for _, row in bug_df.iterrows():
        ticket_id = f"TCKT-{ticket_counter:04d}"
        ticket_counter+=1
        tickets.append({
            "ticket_number" : ticket_id,
            "ticket_type": "Bug",
            "description": row.get("content", ""),
            "steps_to_reproduce": row.get("steps_to_reproduce", ""),
            "platform_info": row.get("platform_info", ""),
            "severity": row.get("severity", ""),
            "priority": "High" if row.get("severity") == "High" else row.get("predicted_priority","Low"),
            "created_at" : timestamp_now
        })

    for _, row in feature_df.iterrows():
        ticket_id = f"TCKT-{ticket_counter:04d}"
        ticket_counter+=1
        tickets.append({
            "ticket_number": ticket_id,
            "ticket_type": "Feature Request",
            "description": row.get("content", ""),
            "demand_level": row.get("demand_level", ""),
            "priority": "High" if row.get("demand_level") == "High" else row.get("predicted_priority","Low"),
            "created_at" : timestamp_now
        })
    tickets_df = pd.DataFrame(tickets)
    print("----GENERATED TICKETS FILE----\n",tickets_df.head())
    tickets_df.to_csv(ticket_file_path, index=False)
    return f"✅ Tickets generation complete. Output saved to {ticket_file_path}"