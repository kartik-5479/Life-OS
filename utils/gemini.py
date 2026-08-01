import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()


@st.cache_resource
def get_gemini_client():
    return genai.Client(
        api_key=os.getenv("GEMINI_API_KEY")
    )


def test_gemini():
    client = get_gemini_client()

    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents="Reply with exactly these two words: Connection Successful"
        )

        return response.text or "Connection Successful"

    except Exception as e:
        return f"❌ {str(e)}"


def get_ai_coaching(summary):

    client = get_gemini_client()

    prompt = f"""
You are Life-OS, an AI wellbeing and productivity coach.

Today's screen time summary:

{summary}

Analyze the user's screen habits.

Instructions:
- Be brutally honest but respectful.
- Don't simply say "use your phone less."
- Mention which categories consumed the most time.
- If Social Media is high, recommend real-world alternatives such as gym, walking, cycling, reading, journaling, meditation, cooking, or spending time with family.
- If Entertainment is high, recommend replacing some of that time with productive hobbies.
- If Coding or Education is high, appreciate the effort but encourage regular breaks.
- End with one motivational sentence.
- Keep the response between 150 and 200 words.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        return response.text or "No response generated."

    except Exception as e:
        return f"⚠️ Gemini Error:\n\n{str(e)}"