class InsightLogicFilter:
    REQUIRED_KEYS = ["teamRedCards", "teamScore", "opponentScore"]

    @staticmethod
    def should_generate(data: dict) -> bool:
        missing_keys = [key for key in InsightLogicFilter.REQUIRED_KEYS if key not in data]
        if missing_keys:
            raise ValueError(", ".join(missing_keys))

        return data["teamRedCards"] >= 1 and data["teamScore"] == data["opponentScore"]

