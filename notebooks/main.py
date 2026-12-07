
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Locate project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from project root
load_dotenv(BASE_DIR / ".env")

# Get API key
api_key = os.getenv("Google_Gemini_API_Key")

if not api_key:
    raise ValueError("Google_Gemini_API_Key not found. Check your .env file.")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key
)

# Generate response
response = llm.invoke("Write a JavaScript closure example")

print(response.content)
