import os
import PyPDF2 as pdf
import streamlit as st
from google import genai

client = genai.Client(api_key="GOOGLE_API_KEY")
st.set_page_config(page_title="Smart Application Tracking System", page_icon=":robot:")
input_prompt = """
You are a skilled and very experienced ATS...
Resume:{extracted_text}
Description:{jd}

I want the only response in 3 sectors as follows:
• Job Description Match:
• MissingKeywords:
• Profile Summary:
"""

st.title("SMART APPLICATION TRACKING SYSTEM")
st.text("Improve Your Resume ATS Score")

jd = st.text_area("Paste the Job Description")
uploaded_file = st.file_uploader("Upload Your Resume", type="pdf")

submit = st.button("Submit")


if submit:
    if uploaded_file is not None:
        reader = pdf.PdfReader(uploaded_file)
        extracted_text = ""
        for page in reader.pages:
            extracted_text += str(page.extract_text())

        final_prompt = input_prompt.format(
            extracted_text=extracted_text,
            jd=jd
        )

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=final_prompt
        )

        st.write(response.text)

