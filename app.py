import streamlit as st
import json
from model import analyze_email
from email_parser import EmailAnalysis

st.title("📧 Email Intent & Urgency Detector")

email_text = st.text_area(
    "Enter Email Text"
)

if st.button("Analyze"):

    if not email_text.strip():
        st.warning("Please enter emmail text")
    else:
        try:

            response = analyze_email(email_text)

            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()

            data = json.loads(response)
            result = EmailAnalysis(**data)

            st.success("Analysis Complete")

            st.subheader("Intent")
            st.write(result.intent)

            st.subheader("Urgency")
            st.write(result.urgency)

            st.subheader("Tone")
            st.write(result.tone)

            st.subheader("JSON Output")
            st.json(data)

        except Exception as e:
            st.json(data)

    # result = analyze_email(email_text)

    # st.write("### Intent")
    # st.write(result.intent)

    # st.write("### Urgency")
    # st.write(result.urgency)

    # st.write("### Tone")
    # st.write(result.tone)