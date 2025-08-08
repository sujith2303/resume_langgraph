import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def make_llm() -> ChatGoogleGenerativeAI:
    load_dotenv()
    model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    temperature = float(os.getenv("TEMPERATURE", "0.2"))
    # Expects GOOGLE_API_KEY in environment
    return ChatGoogleGenerativeAI(model=model, temperature=temperature)
