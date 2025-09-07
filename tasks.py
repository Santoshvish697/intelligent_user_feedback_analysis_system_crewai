from crewai import Task
from agents import feedback_classifier_agent, bug_analysis_agent, feature_extractor_agent, ticket_creator_agent, quality_critic_agent

classify_task = Task(
    description="Classify feedback into categories and priorities using dummy rules",
    agent=feedback_classifier_agent,
    expected_output="A classified dataframe saved as classified_feedback.csv",
)

bug_analysis_task = Task(
    description = "Analyze only bug feedback entries to extract technical details steps to reproduce, platform information, and severity assessment.",
    agent = bug_analysis_agent,
    expected_output="The combined dataframe with columns: Steps to reproduce, Platoform Information, Severity",
)

feature_extractor_task = Task(
    description = "Analyze only feature requests from the feedback to estimate the user demand/impact of each feature request.",
    agent=feature_extractor_agent,
    expected_output="The combined dataframe containing only feature request category with demand_level column"
)

ticket_creator_task = Task(
    description="Generate structured tickets and store them in 1 CSV file which contains only bugs and feature requests",
    agent = ticket_creator_agent,
    expected_output="Structured CSV file containing all the tickets"
)

critic_task = Task(
    description="Evaluate the tickets based on completeness and accuracy. Give each ticket quality score and assign a priority to each ticket such as P1 (High priority), P2, P3 (Low Priority)",
    agent = quality_critic_agent,
    expected_output="Structured CSV file containing all the tickets along with their quality score, priority order and review"
)