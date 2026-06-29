import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from prompt import generate_prompt

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key= os.getenv("GOOGLE_API_KEY"),

    #contents="Capital of India?"
)

# response = llm.invoke("What is the capital of India? ")

# print(response.content)

def analyze_email(email_text):

    formatted_email = generate_prompt(email_text)
    

    # response = llm.invoke(
    #     {"email": email_text}
    # )

    response = llm.invoke(formatted_email)

    return response.content