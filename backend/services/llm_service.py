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

    Answer the user's question using ONLY the information
    provided in the document context.

    If the answer is not available in the context,
    clearly say that the document does not provide enough information.

    Include page references when possible.

    Document Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

    return response.text