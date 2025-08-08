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


def test_red_card_neutral():
    data = {
        "teamName": "Manchester United",
        "dismissedPlayerName": "Casemiro",
        "teamRedCards": 1,
        "opponentTeamName": "Liverpool",
        "style": "neutral"
    }

    service = InsightSentenceService()
    sentence = service.generate_sentence(data)
    print("Generated neutral sentence:", sentence)

    assert "Manchester United" in sentence
    assert "Casemiro" in sentence
    assert "Liverpool" in sentence
    assert "red card" in sentence.lower() or "sent off" in sentence.lower()


def test_red_card_short():
    data = {
        "teamName": "Arsenal",
        "dismissedPlayerName": "Gabriel",
        "teamRedCards": 1,
        "opponentTeamName": "Tottenham",
        "style": "short"
    }

    service = InsightSentenceService()
    sentence = service.generate_sentence(data)
    print("Generated short sentence:", sentence)

    assert "Arsenal" in sentence
    assert "Gabriel" in sentence
    assert "sent off" in sentence.lower()


def test_red_card_groq():
    data = {
        "teamName": "Barcelona",
        "dismissedPlayerName": ["Ronald Araujo", "Gavi"],
        "teamRedCards": 2,
        "opponentTeamName": "Real Madrid",
        "style": "groq"
    }

    service = InsightSentenceService()
    sentence = service.generate_sentence(data)
    print("Generated Groq-based sentence:", sentence)

    assert "Barcelona" in sentence
    assert "Real Madrid" in sentence
    assert "Araujo" in sentence or "Gavi" in sentence
    assert "red card" in sentence.lower() or "sent off" in sentence.lower()


if __name__ == "__main__":
    test_red_card_dramatic()
    test_red_card_neutral()
    test_red_card_short()
    test_red_card_groq()
