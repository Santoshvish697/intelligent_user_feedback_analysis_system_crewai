from crewai import Agent
from tools.feedback_classifier import feedback_classifier
from tools.bug_analysis import bug_analysis_tool
from tools.feature_extractor import feature_extractor_tool
from tools.ticket_creator import ticket_creator_tool
from tools.quality_critic import quality_critic_tool
from utils.constants import (
    DATA_OUTPUT_PATH, METRICS_FILE, PROCESSING_LOG_FILE, GENERATED_TICKETS_FILE, EXPECTED_CLASSIFICATIONS_FILE, now_str
)

# --- Feedback Classifier Agent ---
feedback_classifier_agent = Agent(
    name="Feedback Classifier Agent",
    role="Feedback Classifier",
    goal="Classify feedback entries into categories and priorities",
    backstory="This agent analyzes the combined dataframe and assigns categories, priorities, and suggested titles",
    tools=[feedback_classifier],
    verbose=True,
)

bug_analysis_agent = Agent(
    role = "Bug Analysis Agent",
    goal = "Analyze feedback of the Bug category of feedback and extract technical details and steps to reproduce the bug.",
    backstory = "This agent analyzes the bug reports and provides clear technical details on severity, platform information and steps to reproduce the bug",
    tools=[bug_analysis_tool],
    verbose = True
)

feature_extractor_agent = Agent(
    role = "Feature Extractor Agent",
    goal = "Analyze the feedback of the feature requests category type and estimate the user impact/demand.",
    backstory="This agent estimate the user impact and demand of the feature requests to prioritize the most important and high demand features for implementation.",
    tools = [feature_extractor_tool],
    verbose=True
)

ticket_creator_agent = Agent(
    role = "Ticket Creator",
    goal = "Generate structured tickets only for bugs and feature request categories of feedback",
    backstory= "This agent takes bugs and feature requests to log them into structured tickets.",
    tools = [ticket_creator_tool]
)

quality_critic_agent = Agent(
    role = "Quality Critic",
    goal = "Review the tickets for completeness and accuracy. Prioritize these tickets into scores",
    backstory="This agent evaluates and prioritizes tickets based on completeness and accuracy.",
    tools = [quality_critic_tool]
)

