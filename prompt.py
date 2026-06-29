
def generate_prompt(email_text):
    prompt=f"""

You are an AI Email Analyzer.
Analyze the following email and return:
1. Intent Category
2. Urgency Level (High, Medium, Low)
3. Short Summary
4. Suggested Action

Intent categories can include:
- Complaint
- Inquiry
- Support Request
- Meetiing Request
- Follow-up
- Sales
- HR Query
- Feedback
- Other

Email:
\"\"\"
{email_text}
\"\"\"

Return Only valid Json in this format:
{{
    "intent": "",
    "urgency": "",
    "tone": ""
}}


"""
    return prompt