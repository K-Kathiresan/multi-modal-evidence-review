from google import genai
from PIL import Image
import json

import time
from google import genai


from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_images(image_paths):

    images = []

    for path in image_paths:
        images.append(Image.open(path))

    prompt = """
You are an insurance damage assessment assistant.

Analyze the images and return ONLY valid JSON.

Allowed object_detected:
car, laptop, package, unknown

Allowed issue_type:
dent, scratch, crack, glass_shatter,
broken_part, missing_part,
torn_packaging, crushed_packaging,
water_damage, stain,
none, unknown

Allowed severity:
none, low, medium, high

Return this JSON schema:

{
  "object_detected": "",
  "damage_visible": true,
  "issue_type": "",
  "object_part": "",
  "severity": "",
  "supporting_image_ids": []
}

Do not return explanations.
Return JSON only.
"""

    response = generate_with_retry(
        GEMINI_MODEL,
        [prompt, *images]
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    text = text.strip()

    result = json.loads(text)

    if isinstance(result, list):
        result = result[0]

    return result

def generate_with_retry(model, contents, max_retries=5):
    for attempt in range(max_retries):
        try:
            return client.models.generate_content(
                model=model,
                contents=contents
            )

        except Exception as e:

            print(f"Attempt {attempt + 1} failed: {e}")

            if attempt == max_retries - 1:
                raise

            error_text = str(e)

            if "429" in error_text:
                wait_time = 30 * (attempt + 1)

                print(
                    f"Rate limit detected. Waiting {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                time.sleep(5)