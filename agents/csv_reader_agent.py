from crewai import Agent
from tools.csv_processor import CSVProcessorTool

def create_csv_agent():
    csv_reader_agent = Agent (
        role = 'CSV Reader Agent',
        goal = 'Read and merge feedback from 2 CSV files into a single pandas dataframe',
        backstory = 'You specialize in loading and parsing the CSV files into a structured format for procesing',
        verbose = True,
        allow_delegation = False, 
        tools = [CSVProcessorTool()]
    )
    return csv_reader_agent
