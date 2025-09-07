import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from crewai import Crew, Process

from user_feedback_analysis_system import crew
from utils.constants import (DATA_INPUT_PATH, DATA_OUTPUT_PATH, SUPPORT_EMAILS_FILE, APP_REVIEWS_FILE, EXPECTED_CLASSIFICATIONS_FILE, GENERATED_TICKETS_FILE, METRICS_FILE, PROCESSING_LOG_FILE)
from agents import feedback_classifier_agent, bug_analysis_agent, feature_extractor_agent, ticket_creator_agent, quality_critic_agent
from tasks import classify_task, bug_analysis_task, feature_extractor_task, ticket_creator_task, critic_task

def run_crewai_pipeline(bug_threshold = 0.5,feature_threshold = 0.5):
    inputs = {
        "bug_threshold" : bug_threshold,
        "feature_threshold" : feature_threshold
    }
    outputs = crew.kickoff(inputs = inputs)
    return "✅ Completed ticket creation and prioritization"

# -- Sidebar Config ---
st.set_page_config(page_title="Intelligent User Feedback Analysis and Action System",layout="wide")
st.title("AI-Powered Feedback & Ticket Processing Dashboard")
st.sidebar.header("⚙️Configuration panel")
bug_threshold = st.sidebar.slider("Bug Detection Threshold",0.0,1.0,0.5,0.1)
feature_threshold = st.sidebar.slider("Feature Request Threshold", 0.0, 1.0, 0.5, 0.1)
st.sidebar.markdown("---")
st.sidebar.info("Adjust thresholds to fine-tune classification sensitivity.")

feedback_file_path = f"{DATA_OUTPUT_PATH}/combined.csv"
feedback_df = pd.read_csv(feedback_file_path)


if st.button("🚀 Process Feedback with CrewAI"):
    with st.spinner("Running CrewAI multi-agent pipeline...."):
        op = run_crewai_pipeline(bug_threshold,feature_threshold)
    st.session_state["tickets_df"] = pd.read_csv(f"{DATA_OUTPUT_PATH}/generated_tickets.csv")
    st.session_state["bug_df"] = pd.read_csv(f"{DATA_OUTPUT_PATH}/bug_analysis_output.csv")
    st.session_state["feature_df"] = pd.read_csv(f"{DATA_OUTPUT_PATH}/feature_classification.csv")
    st.session_state["tickets_with_review_df"] = pd.read_csv(f"{DATA_OUTPUT_PATH}/tickets_reviewed.csv")
    st.session_state["feedback_df"] = pd.read_csv(f"{DATA_OUTPUT_PATH}/combined.csv")
    
if all(k in st.session_state for k in ["tickets_df", "bug_df", "feature_df", "tickets_with_review_df", "feedback_df"]):
    tickets_df = st.session_state["tickets_df"]
    bug_df = st.session_state["bug_df"]
    feature_df = st.session_state["feature_df"]
    feedback_df = st.session_state["feedback_df"]
    reviewed_tickets_df = st.session_state["tickets_with_review_df"]
    
    st.header("📊 Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Feedback", len(feedback_df))
    with col2:
        st.metric("Generated Tickets",len(tickets_df))
    with col3:
        st.metric("Bugs Found",len(bug_df))
    with col4:
        st.metric("Feature Requests Found", len(feature_df))
    
    st.subheader("📈 Analytics")
    fig,ax = plt.subplots(figsize = (6,2))
    counts= tickets_df["ticket_type"].value_counts()
    counts.plot(kind="bar", ax=ax)    
    ax.tick_params(axis="x", labelsize=5)  # X-axis labels font size
    ax.tick_params(axis="y", labelsize=5)  # Y-axis labels font size
    plt.setp(ax.get_xticklabels(), rotation=0, ha="center")
    
    for i, value in enumerate(counts):
        ax.text(i, value + 0.1, str(value), ha="center", va="bottom", fontsize=3)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # -- Manual Override ---
    st.subheader("✏️Manual Override: Review & Edit Tickets")
    edited_df = st.data_editor(reviewed_tickets_df, num_rows="dynamic", use_container_width=True)
    st.session_state["tickets_with_review_df"] = edited_df
    
    if st.button("Approve Tickets"):
        print("Tickets with review clicked!")
        st.session_state["tickets_with_review_df"].to_csv(f"{DATA_OUTPUT_PATH}/final_tickets.csv",index = False)
        st.success(f"Tickets approved and saved to final_tickets.csv ✅")