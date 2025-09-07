from crewai import Agent
from tools.csv_processor import csv_processor_tool

def create_feedback_classifier_agent():
    return Agent(
        role='Feedback Classifier',
        goal='Classify user feedback into categories: Bug, Feature Request, Praise, Complaint, or Spam',
        backstory="""You are an expert in natural language processing and sentiment 
        analysis. You can accurately categorize user feedback based on content, 
        tone, and keywords. You understand the difference between technical issues, 
        feature requests, complaints, praise, and spam content.""",
        tools=[csv_processor_tool],
        verbose=True,
        allow_delegation=False
    )