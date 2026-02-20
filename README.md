Smart Application Tracking System (AI-Powered ATS)

An AI-powered Resume Screening System built using Python, Streamlit, and Google Gemini API that simulates a real-world Applicant Tracking System (ATS).

This project analyzes resumes against job descriptions and provides:

📊 Job Match Percentage

🔑 Missing Keywords Detection

📝 AI-Generated Profile Summary

💡 Resume Improvement Suggestions

📌 Problem Statement

In today’s competitive job market, most companies use Applicant Tracking Systems (ATS) to automatically filter resumes based on keyword matching and role relevance.

Many qualified candidates get rejected due to:

Missing critical keywords

Poor resume optimization

Improper alignment with Job Description

This project solves that problem by using Generative AI to simulate an intelligent ATS and provide actionable insights.

🚀 Features

✅ PDF Resume Parsing

✅ Job Description Text Analysis

✅ AI-Based Keyword Matching

✅ Missing Skill Detection

✅ Match Percentage Estimation

✅ Resume Improvement Suggestions

✅ Clean and Interactive Streamlit UI

🛠 Tech Stack
Technology	Purpose
Python 3.10	Backend Logic
Streamlit	Web Interface
Google Gemini API	AI Analysis
PyPDF2	Resume Parsing
python-dotenv	Secure API Handling


How It Works

User uploads resume (PDF format)

Resume text is extracted using PyPDF2

Job Description is taken as input

A structured AI prompt is generated

Gemini API analyzes resume vs JD

System outputs:

Match %

Missing Keywords

Profile Summary

Example Output
Job Description Match: 78%

Missing Keywords:
- REST APIs
- Microservices
- Docker

Profile Summary:
Strong backend developer with experience in Java and Spring Boot...
