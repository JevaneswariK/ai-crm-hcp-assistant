import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def extract_json(text):
    """Extract JSON from LLM output"""
    try:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        pass
    return None


def call_llm(prompt: str):
    try:
        # SMART MODE: decide JSON vs TEXT
        is_json_required = "Return ONLY valid JSON" in prompt

        system_message = (
            "Return ONLY valid JSON."
            if is_json_required
            else "Respond in plain text only. Do NOT return JSON."
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        print("\n===== LLM RAW OUTPUT =====")
        print(content)
        print("==========================\n")

        # If JSON expected → parse
        if is_json_required:
            try:
                return json.loads(content)
            except:
                extracted = extract_json(content)
                if extracted:
                    return extracted
                return {}

        # If TEXT expected → return clean text
        return content

    except Exception as e:
        return {"error": str(e)}