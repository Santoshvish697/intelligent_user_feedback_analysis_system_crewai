import os
import csv
from datetime import datetime
from functools import wraps
from utils.constants import DATA_OUTPUT_PATH

def log_to_csv(agent_name, task_name, input_data,output_data,status = "success"):
    processing_log_file_path = f"{DATA_OUTPUT_PATH}/processing_log.csv"

    # Ensure the directory exists
    os.makedirs(os.path.dirname(processing_log_file_path), exist_ok=True)

    # Initialize CSV file with header if not present
    if not os.path.exists(processing_log_file_path):
        with open(processing_log_file_path, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "agent", "task", "input", "output", "status"])
    # Append log entry
    print("Writing Logs")
    with open(processing_log_file_path, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().isoformat(),
            agent_name,
            task_name,
            str(input_data)[:300],
            str(output_data)[:300],
            status
        ])
