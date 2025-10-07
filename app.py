import streamlit as st
import os
import pandas as pd
import PyPDF2
import nltk
import re
from models.main import extract_text_from_pdf, clean_text, generate_resume

# Set up output folder
if not os.path.exists("output"):
    os.makedirs("output")

st.title("AutoCVBuilder - AI Resume Generator")

st.write("Fill in your details or upload your existing resume to generate a professional one.")

# Option 1: Manual Input
st.header("Enter Your Details")
name = st.text_input("Full Name")
email = st.text_input("Email Address")
phone = st.text_input("Phone Number")
education = st.text_area("Education Details")
experience = st.text_area("Work Experience")
skills = st.text_area("Skills (comma-separated)")
role = st.text_input("Target Job Role (e.g., Data Scientist, Marketing Manager)")

# Option 2: Upload Resume
st.header(" OR Upload Existing Resume")
uploaded_file = st.file_uploader("Upload PDF Resume", type=["pdf"])

if st.button("Generate Resume"):
    user_data = {}

    # Extract text from uploaded PDF if given
    if uploaded_file is not None:
        raw_text = extract_text_from_pdf(uploaded_file)
        cleaned_text = clean_text(raw_text)
        user_data["extracted_text"] = cleaned_text
        st.success("Text extracted successfully from uploaded resume!")

    # If manual input provided
    else:
        user_data = {
            "name": name,
            "email": email,
            "phone": phone,
            "education": education,
            "experience": experience,
            "skills": skills,
            "role": role
        }

    # Generate final resume
    resume_path = generate_resume(user_data)
    if resume_path:
        st.success("Resume generated successfully!")
        st.download_button(
            label="Download Resume",
            data=open(resume_path, "rb"),
            file_name=os.path.basename(resume_path),
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
