import os
from dotenv import load_dotenv
from google import genai
import time

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_llm(prompt, system=None, retries=4):
    """Send a prompt to Gemini and return its text answer. Retries on temporary errors."""
    config = {"system_instruction": system} if system else None
    for attempt in range(retries):
        try:
            response = _client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=config,
            )
            return response.text
        except Exception as e:
            temporary = "503" in str(e) or "429" in str(e)
            if not temporary or attempt == retries - 1:
                raise
            time.sleep(3 * 2 ** attempt)
    return response.text