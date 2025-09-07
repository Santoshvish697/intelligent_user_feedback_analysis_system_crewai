
# 🛠️ Intelligent User Feedback Analysis and Action System

This project implements a multi-agent system using **CrewAI** to intelligently process user feedback and generate structured tickets. The system consists of several agents that work together to classify feedback, analyze bugs, extract feature requests, create tickets, and perform quality reviews.

---

## ✅ Features

- ✅ Feedback Classification into categories:
    - Bug  
    - Feature Request  
    - Praise  
    - Complaint  
    - Spam  
- ✅ Bug Analysis: Extracts steps to reproduce, platform info, severity assessment  
- ✅ Feature Extraction: Estimates demand (High / Medium / Low) for feature requests  
- ✅ Ticket Creation: Generates structured tickets from Bug/Feature Request analysis  
- ✅ Quality Critic: Prioritizes most complete and important tickets  
- ✅ Processing logs saved to CSV  
- ✅ Streamlit Frontend for dashboard, configuration, and manual ticket override  

---

## 📁 Project Structure

```
├── data/
│   ├── input/
│   │   ├── app_reviews.csv
│   │   └── support_emails.csv
│   │   └── expected_classifications.csv
│   └── output/
│       ├── generated_tickets.csv (Required output)   
│       ├── processing_log.csv (Required output)
│       ├── metrics.csv (Required output)
│       ├── feature_classification.csv     
│       ├── combined.csv (Combined User email and App store review feedback)
│       ├── classifications_output.csv
│       ├── bug_analysis_output.csv

│       ├── metrics.csv
│       
│       ├── tickets_reviewed.csv
│       └── final_tickets.csv
├── tools/
│   ├── csv_processor.py
│   ├── feedback_classifier.py
│   ├── feature_extractor.py
│   ├── bug_analysis.py
│   ├── feature_extractor.py
│   ├── ticket_creator.py
│   ├── quality_critic.py
├── agents.py
├── csv_logger.py
├── tasks.py
├── user_feedback_analysis_system.py 
├── streamlit_app/
│   ├── app.py
├── requirements.txt
└── README.md
```

---

## ⚡ Installation

1. Download the zip file and extract the project folder into your desired directory.

2. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```
---

## 🚀 Run the CrewAI Workflow

The workflow can be triggered using the `streamlit_app/app.py` file:  
```bash
streamlit run app.py
```

This will:  
- Read input files  
- Classify feedback  
- Perform bug analysis & feature extraction  
- Create tickets  
- Apply quality critique  
- Save results and logs to `data/output/`

---

## 🌐 Run the Streamlit App

1. Start the Streamlit frontend  
   ```bash
   streamlit run streamlit_app.py
   ```

2. Access the app at:  
   ```
   http://localhost:8501
   ```

---

### 🔧 Streamlit App Features

- 📊 Dashboard overview of feedback and generated tickets  
- ⚙️ Configuration panel to adjust classification thresholds  
- ✏️ Manual override to edit & approve tickets  
- 📈 Analytics to visualize processing statistics  

---

## ✅ Notes
- You can view the final 3 outputs: generated_tickets.csv, metrics.csv and processing_log.csv under the data/output directory.
- No file upload is required; the app reads from the predefined input and output paths.  
- Logs are automatically saved in `data/output/processing_log.csv`.  
