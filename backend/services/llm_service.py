import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_answer(question: str, context: str):
    
    prompt = f"""
You are DocuMind AI, an intelligent document assistant.

Your task is to answer the user's request using ONLY
the information provided in the document context.

IMPORTANT RULES:
1. Do not invent facts or information.
2. If information is missing, clearly mention it.
3. Use simple, clear and professional English.
4. Organize your response using headings and bullet points.
5. Include page references whenever possible.
6. Avoid unnecessary repetition.

DOCUMENT CONTEXT:
{context}

USER REQUEST:
{question}

YOUR RESPONSE:
"""


    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)
    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text

    return response.text