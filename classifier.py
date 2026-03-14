# classifier.py

import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

#client = OpenAI()
api_key = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

CLASSIFIER_PROMPT = """
Your task is to classify the user's intent.

Choose one label from:
code
data
writing
career
unclear

Return ONLY a JSON object with this format:

{
 "intent": "label",
 "confidence": 0.0
}

Confidence must be a number between 0 and 1.
Do not include any explanation.
"""

def classify_intent(message: str):

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": CLASSIFIER_PROMPT},
                {"role": "user", "content": message}
            ],
            temperature=0
        )

        text = response.choices[0].message.content

        result = json.loads(text)

        return result
    
    # except Exception:

    #     # fallback if JSON parsing fails
    #     return {
    #         "intent": "unclear",
    #         "confidence": 0.0
    #     }

    except Exception as e:

        print("Classifier Error:", e)

        return {
        "intent": "unclear",
        "confidence": 0.0
        }

