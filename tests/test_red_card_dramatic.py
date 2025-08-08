import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from service.insight_sentence_service import InsightSentenceService

def test_red_card_dramatic():
    data = {
        "teamName": "Chelsea",
        "dismissedPlayerName": "M. Gusto",
        "teamRedCards": 1,
        "opponentTeamName": "Aston Villa",
        "style": "dramatic"
    }

    service = InsightSentenceService()
    sentence = service.generate_sentence(data)
    print("Generated dramatic sentence:", sentence)

    assert "Chelsea" in sentence
    assert "M. Gusto" in sentence
    assert "Aston Villa" in sentence
    assert "red card" in sentence.lower() or "sent off" in sentence.lower()

if __name__ == "__main__":
    test_red_card_dramatic()
