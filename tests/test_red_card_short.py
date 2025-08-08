import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from service.insight_sentence_service import InsightSentenceService
from shared.insight_examples import red_card_short

def test_red_card_sentence_short():
    data = red_card_short()
    service = InsightSentenceService()
    sentence = service.generate_sentence(data)

    print("Generated short sentence:", sentence)

    assert "Chelsea" in sentence
    assert "M. Gusto" in sentence
    assert "sent off" in sentence.lower()

if __name__ == "__main__":
    test_red_card_sentence_short()
