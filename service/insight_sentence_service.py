from groq import Groq
from groq_client.insight_sentence_generator import InsightSentenceGenerator
import os
from dotenv import load_dotenv

class InsightSentenceService:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is not set in the environment!")

        client = Groq(api_key=api_key)
        self.generator = InsightSentenceGenerator(client)

    def generate_sentence(self, data: dict) -> str:
        return self.generator.generate(data)
