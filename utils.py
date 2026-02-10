from google import genai
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SEARCH_API_KEY = os.getenv("GOOGLE_SEARCH_API_KEY")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID")

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-2.5-flash"


# Detect real-time queries
def needs_real_time_data(query):
    keywords = ["price", "weather", "today", "current", "now", "bitcoin", "temperature", "news"]
    return any(word in query.lower() for word in keywords)


# Google Search API
def google_search(query):
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "q": query,
        "key": SEARCH_API_KEY,
        "cx": SEARCH_ENGINE_ID
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if "items" in data:
            print("Fetched Real-Time Data:", data["items"][0]["snippet"])
            return data["items"][0]["snippet"]
    except Exception as e:
        print("Search error:", e)

    return ""


# Gemini response
def get_gemini_response(history):

    prompt = """
You are AURA AI, an intelligent assistant.

If real-time information is provided, you MUST use it.
Do NOT say you cannot access real-time data.
"""

    for msg in history:
        role = msg["role"]
        text = msg["parts"][0]
        prompt += f"\n{role}: {text}"

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config={"temperature": 0.6}
    )

    return response.text