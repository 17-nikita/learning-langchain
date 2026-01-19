import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# UPDATED IMPORTS ------------------------
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
# ----------------------------------------

load_dotenv()

# 1. Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    temperature=0.7
)

# 2. Template
template = "Give me 5 career skills in {year}.  Return the result as a JSON object with a key 'skills'."
prompt_template = PromptTemplate.from_template(template)

# 3. Chain
chain = prompt_template | llm | StrOutputParser()

# 4. Run
print("Asking Gemini...")
response = chain.invoke({"year": "2025"})
print(response)