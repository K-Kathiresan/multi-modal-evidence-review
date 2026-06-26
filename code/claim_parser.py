from google import genai
import json

from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def parse_claim(claim_text):

    prompt = f"""
You are extracting insurance claim information.

Conversation:
{claim_text}

Return ONLY JSON.

Allowed issue types:
dent
scratch
crack
glass_shatter
broken_part
missing_part
torn_packaging
crushed_packaging
water_damage
stain
unknown

Return:

{{
    "claimed_issue_type": "",
    "claimed_object_part": ""
}}

If multiple parts are mentioned,
include all parts as a comma-separated string.

Return JSON only.
"""

    try:

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

    except Exception as e:

        print("CLAIM PARSER ERROR")
        print(e)

        return {
            "claimed_issue_type": "unknown",
            "claimed_object_part": ""
        }

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    text = text.strip()

    return json.loads(text)