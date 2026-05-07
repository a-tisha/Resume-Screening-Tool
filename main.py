import streamlit as st
import os
from src.parser import extract_resume_text
from src.ranker import calculate_match_score

# Define a dynamic path relative to this file's location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESUME_PATH = os.path.join(BASE_DIR, "data", "sample_resume.pdf")

st.set_page_config(page_title="Candidate Screener", page_icon="📂")
st.title("📂 Automated Candidate Screener")

# Sidebar for Job Description
st.sidebar.header("Job Parameters")
jd_input = st.sidebar.text_area("Enter Job Description", placeholder="e.g., Seeking a Python Developer...")
must_haves = st.sidebar.multiselect("Must-Have Skills", ["Python", "SQL", "Machine Learning", "FastAPI"])

st.info(f"Targeting local file: {os.path.basename(RESUME_PATH)}")

if st.button("Analyze Local Sample Resume"):
    if os.path.exists(RESUME_PATH):
        with st.spinner("Processing resume..."):
            # Step 1: Extraction (Software Process: Requirement Analysis)
            text = extract_resume_text(RESUME_PATH)
            
            # Step 2: Scoring (Software Process: Design Modeling)
            score = calculate_match_score(jd_input, text, must_haves)
            
            # Step 3: UI Output (Software Process: Web Engineering)
            st.success(f"Analysis Complete for: {os.path.basename(RESUME_PATH)}")
            
            col1, col2 = st.columns(2)
            col1.metric(label="Match Score", value=f"{round(score * 100, 2)}%")
            col2.progress(score)
            
            with st.expander("View Extracted Text"):
                st.text(text)
    else:
        st.error(f"File not found at: {RESUME_PATH}. Please check the 'data' folder.")