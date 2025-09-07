from crewai import Crew, Process
import pandas as pd
from datetime import datetime
import json
import logging
from utils.config import Config
from utils.logger import setup_logger

from agents.csv_reader_agent import create_csv_agent
from tasks.csv_reader_task import create_csv_reader_task

class FeedbackAnalysisSystem:
    
    def __init__(self, input_files, list = None):
        self.logger = setup_logger("FeedbackAnalysisSystem")
        self.agents = self._create_agents()
        self.tasks = self._create_tasks()
        self.crew = self._create_crew()
        self.input_files = input_files
        self.logger.info("Feedback Analysis System initialized successfully")
        
    def _create_agents(self):
        self.logger.info("Creating system agents...")
        agents = {
            'csv_reader' : create_csv_agent()
        }
        self.logger.info(f"Created {len(agents)} agents successfully")
        return agents
        
    
    def _create_tasks(self):
        self.logger.info("Creating system tasks...")
        tasks =  [
            create_csv_reader_task(self.agents['csv_reader'])
        ]
        self.logger.info(f"Created {len(tasks)} tasks successfully")
        return tasks
        
    def _create_crew(self):
        self.logger.info("Creating crew...")
        crew =  Crew(
            agents = list(self.agents.values()),
            tasks = self.tasks,
            process = Process.sequential,
            verbose = True
        )
        self.logger.info("Crew created successfully")
        return crew
        
    def process_feedback(self):
        try:
            start_time = datetime.now()
            result = self.crew.kickoff()
            end_time = datetime.now()
            processing_time = (end_time - start_time).total_seconds()
            self.logger.info("="*60)
            self.logger.info("PROCESSING COMPLETED SUCCESSFULLY")
            self.logger.info("="*60)
            self.logger.info(f"Processing time: {processing_time:.2f} seconds")
            self.logger.info("Crew Result:")
            self.logger.info("-" * 40)
            self.logger.info(str(result))
            return True
        except:
            print("Error in feedback processing!")
            return False

if __name__ == "__main__":
    config_obj = Config()
    input_files = [config_obj.SUPPORT_EMAILS_FILE, config_obj.APP_REVIEWS_FILE]
    print(input_files)
    system = FeedbackAnalysisSystem(input_files)
    success = system.process_feedback()
    if success:
        print("\n🎉 System completed successfully! Check the output/ directory for results.")
    else:
        print("\n❌ System failed. Check the logs for details.")
    