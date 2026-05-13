import streamlit as st
import os
from resume_parser import extract_text_from_pdf, clean_text
from utils import compute_similarity
import pandas as pd

st.title("🤖 AI-Powered Resume Ranker")
st.markdown("Upload multiple resumes and paste job description to get best match!")

# Upload resumes
uploaded_files = st.file_uploader("Upload Resumes (PDF only)", type=["pdf"], accept_multiple_files=True)

# Job description
jd_input = st.text_area("Paste Job Description here", height=200)

if st.button("Rank Resumes"):
    if not uploaded_files or not jd_input:
        st.warning("Please upload resumes and paste job description.")
    else:
        results = []
        jd_clean = clean_text(jd_input)

        for file in uploaded_files:
            resume_text = extract_text_from_pdf(file)
            resume_clean = clean_text(resume_text)

            score = compute_similarity(jd_clean, resume_clean)
            results.append({"Resume": file.name, "Match Score (%)": round(score * 100, 2)})

        df = pd.DataFrame(sorted(results, key=lambda x: x["Match Score (%)"], reverse=True))
        st.success("Top Matches:")
        st.dataframe(df)

       












        # custom CSS
        st.markdown(
            """"
            <style>
            .custom-title {
                color: blue;  /* blue color */
                font-size: 40px;
                font-weight: bold:
                text-align: center;
                margin-bottom: 20px;
             }
            </style>
            """,
            unsafe_allow_html=True)
                 
                    
                    
                    
                    
                    
                    
        
          

           

