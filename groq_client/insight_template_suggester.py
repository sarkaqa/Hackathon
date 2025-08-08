from groq import Groq
import os
from dotenv import load_dotenv
import re

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

class InsightTemplateSuggester:
    def __init__(self):
        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from environment.")
        self.client = Groq(api_key=api_key)

    def suggest_templates(self, existing_templates: list, event_types: list) -> list:
        formatted_templates = "\n".join(f"- {template}" for template in existing_templates)
        formatted_event_types = "\n".join(f"- {event}" for event in event_types)

        prompt = (
            "You are a football commentary assistant trained to generate insightful match event templates.\n\n"
            "Below are the **existing insight templates**:\n"
            f"{formatted_templates}\n\n"
            "And below are the **known match event types**:\n"
            f"{formatted_event_types}\n\n"
            " Now, based on this information, suggest 15–20 NEW and CREATIVE insight templates "
            "that are *not* already covered. Avoid duplication. Keep them concise and follow this format:\n\n"
            "`TEMPLATE_IDENTIFIER`: Short description"
        )

        response = self.client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[{"role": "user", "content": prompt}],
            temperature=1.0,
            top_p=1,
            max_completion_tokens=500
        )

        raw_output = response.choices[0].message.content.strip().split("\n")

        cleaned_output = []
        for line in raw_output:

            cleaned_line = re.sub(r"`([^`]+)`", r'"\1"', line)
            cleaned_output.append(cleaned_line.strip())

        return cleaned_output
