class InsightLogicFilter:
    @staticmethod
    def should_generate_sentence(data: dict) -> bool:

        red_cards = data.get("teamRedCards", 0)
        team_score = data.get("teamScore")
        opponent_score = data.get("opponentScore")

        if red_cards > 0 and team_score == opponent_score:
            return True
        return False
