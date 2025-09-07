from crewai.tools import BaseTool
import pandas as pd
from typing import Type, List, Optional, Dict
from pydantic import BaseModel, Field
from utils.config import Config
import os

class CSVProcessorInput(BaseModel):
    file_path: str = Field(description="Path to the CSV file")
    reviews_file_path: str = Field(description="Path to Reviews CSV file")
    emails_file_path: str = Field(description="Path to Reviews CSV file")
    operation: str = Field(description="Operation to perform: 'read', 'write', 'validate'")
    data: dict = Field(default=None, description="Data to write (for write operations)")



class CSVProcessorTool(BaseTool):
    name: str = "CSV Processor"
    description: str = "Tool for reading, writing, and validating CSV files"
    
    def __init__(self):
        self.config = Config()

    def _run(self, file_path, operation: str, data: dict = None) -> str:
        try:
            if operation == "read":
                reviews_df = pd.read_csv(self.config.APP_REVIEWS_FILE)
                emails_df = pd.read_csv(self.config.SUPPORT_EMAILS_FILE)

                # Add reviews
                for _, row in reviews_df.iterrows():
                    self.merged_data.append({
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
                    self.merged_data.append({
                        "source_id": row["email_id"],
                        "source_type": "support_email",
                        "content": f"Subject: {row['subject']} | Body: {row['body']}",
                        "priority": row.get("priority"),
                        "sender_email": row.get("sender_email"),
                        "timestamp": row.get("timestamp")
                    })
                output_file = f"{self.config.DATA_OUTPUT_PATH}merged_feedback_data.csv"
                os.makedirs(self.config.DATA_OUTPUT_PATH, exist_ok=True)
                self.merged_data.to_csv(output_file, index=False)
                return f''''''
            
            elif operation == "write" and data:
                df = pd.DataFrame(data)
                df.to_csv(file_path, index=False)
                return f"Successfully wrote {len(df)} rows to {file_path}"
            
            elif operation == "validate":
                df = pd.read_csv(file_path)
                missing_values = df.isnull().sum().sum()
                return f"Validation complete. Rows: {len(df)}, Missing values: {missing_values}"
            
        except Exception as e:
            return f"Error in CSV operation: {str(e)}"

csv_processor_tool = CSVProcessorTool()