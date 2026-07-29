import os
import json
from datetime import datetime

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise Exception("GEMINI_API_KEY not found.")

client = genai.Client(api_key=API_KEY)

today = datetime.now().strftime("%d %B %Y")

PROMPT = f"""
You are an AI Educator.

Generate today's AI WhatsApp Status.

Return ONLY valid JSON.

{{
"title":"",
"fact":"",
"tool":"",
"teacher_tip":"",
"student_challenge":"",
"quote":"",
"hashtags":[]
}}

Requirements:

- fact = maximum 25 words
- tool = one AI tool
- teacher_tip = one sentence
- student_challenge = one sentence
- quote = motivational
- hashtags = exactly 5

Today's Date:
{today}
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=PROMPT
)

text = response.text.strip()

if text.startswith("```"):
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

data = json.loads(text)

os.makedirs("output", exist_ok=True)

with open("output/content.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Content Generated Successfully!")

print(json.dumps(data, indent=4))
