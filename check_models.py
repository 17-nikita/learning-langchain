import os
from dotenv import load_dotenv
import google.generativeai as genai

# 1. Load your key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("Checking available models for your API key...")

try:
    # 2. Ask Google for the list
    for m in genai.list_models():
        # Only show models that can generate content (Chat models)
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"Error: {e}")