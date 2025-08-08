import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from service.insight_sentence_service import InsightSentenceService
from shared.insight_examples import red_card_groq_style

def test_red_card_sentence_groq():
    data = red_card_groq_style()
    service = InsightSentenceService()
    sentence = service.generate_sentence(data)

    print("Generated groq-style sentence:", sentence)

    assert "Chelsea" in sentence
    assert "M. Gusto" in sentence or "Reece James" in sentence
    assert "Aston Villa" in sentence

if __name__ == "__main__":
    test_red_card_sentence_groq()
