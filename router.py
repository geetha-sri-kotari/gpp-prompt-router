# router.py

import os
from openai import OpenAI
from dotenv import load_dotenv
from prompts import PROMPTS

load_dotenv()

# load groq key
api_key = os.getenv("GROQ_API_KEY")

# create groq client
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


def route_and_respond(message: str, intent_data: dict):

    intent = intent_data.get("intent")
    confidence = intent_data.get("confidence")

    # confidence threshold
    if confidence < 0.7:
        intent = "unclear"

    if intent == "unclear":
        return "I'm not sure what you need. Could you please clarify your request?"

    system_prompt = PROMPTS.get(intent)

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:

        print("Router error:", e)

        return "Something went wrong while generating the response."