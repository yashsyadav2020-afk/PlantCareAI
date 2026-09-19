import streamlit as st
from google import genai
from google.genai import types


def get_gemini_client():
    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


def analyze_plant(image_bytes, mime_type, extra_info=""):

    client = get_gemini_client()

    if client is None:
        return "Gemini API key is not configured."


    prompt = f"""
You are an AI plant-care assistant.

Analyze the uploaded plant image and provide a simple plant-care report.

Include:

1. Possible plant name
2. Visible health condition
3. Possible problem or disease, if visible
4. Possible causes
5. Watering advice
6. Light requirements
7. Fertilizer advice
8. General care recommendations

Important:
- Do not claim a disease diagnosis with certainty.
- If the image is unclear, say identification is uncertain.
- Give simple and practical advice.
- Do not recommend dangerous chemicals.

Additional information from the user:
{extra_info}
"""


    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type=mime_type
                ),
                prompt
            ]
        )

        return response.text


    except Exception as e:

        error = str(e)

        if "503" in error or "UNAVAILABLE" in error:

            return (
                "⚠️ Gemini is temporarily busy right now. "
                "Please try the analysis again in a moment."
            )

        return f"Unable to analyze the image: {error}"