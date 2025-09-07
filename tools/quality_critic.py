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

@tool("quality_critic_tool")
def quality_critic_tool() -> str:
    """
    Reviews generated tickets for completeness & accuracy.
    Adds quality_score, review_comments, and processing_priority.
    """
    ticket_file_path = f"{DATA_OUTPUT_PATH}/generated_tickets.csv"
    
    if not os.path.exists(ticket_file_path):
        raise FileNotFoundError("Run ticket_creator_tool first!")
    
    tickets = pd.read_csv(ticket_file_path)
    
    def evaluate_ticket(row):
        score = 100
        comments = []

        # Required fields
        required_fields = ["ticket_id", "ticket_type","description"]
        for field in required_fields:
            if pd.isna(row.get(field)) or str(row.get(field)).strip() == "":
                comments.append(f"Missing {field}")
                score -= 20

        # Specific validations
        if row["ticket_type"] == "Bug":
            if pd.isna(row.get("steps_to_reproduce")) or str(row.get("steps_to_reproduce")).strip() == "Not provided" or str(row.get("steps_to_reproduce")).strip() == "":
                comments.append("Steps to reproduce missing")
                score -= 15
            if row.get("severity") not in ["Low", "Medium", "High", "Critical"]:
                comments.append("Invalid severity")
                score -= 10

        if row["ticket_type"] == "Feature Request":
            if row.get("demand_level") not in ["Low", "Medium", "High"]:
                comments.append("Invalid demand level")
                score -= 10

        # Priority assignment
        if row["ticket_type"] == "Bug" and row.get("priority") == "High":
            priority = "P1"
        elif row["ticket_type"] == "Feature Request" and row.get("priority") == "High":
            priority = "P2"
        else:
            priority = "P3"

        return pd.Series({
            "quality_score": max(score, 0),
            "review_comments": "; ".join(comments) if comments else "Looks good",
            "processing_priority": priority
        })    
    
    review_df = tickets.apply(evaluate_ticket,axis = 1)
    
    ticket_df_with_review = pd.concat([tickets, review_df],axis = 1)
    
    reviewed_file_path = f"{DATA_OUTPUT_PATH}/tickets_reviewed.csv"
    print("---TICKET REVIEW FILE---\n")
    print(review_df.head())
    
    ticket_df_with_review.to_csv(reviewed_file_path,index=False,mode='w')    
    return f"✅ Tickets Reviewed! Output saved to {reviewed_file_path}"