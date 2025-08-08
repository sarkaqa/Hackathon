class InsightSentenceGenerator:
    def __init__(self, client):
        self.client = client

    def generate(self, data: dict) -> str:
        team_name = data.get("teamName", "Unknown Team")
        player_names = data.get("dismissedPlayerName", [])
        if isinstance(player_names, str):
            player_names = [player_names]

        red_cards = data.get("teamRedCards", "an unknown number of")
        opponent_name = data.get("opponentTeamName", "the opponent")
        style = data.get("style", "dramatic").lower()


        if len(player_names) == 1:
            players_formatted = player_names[0]
        elif len(player_names) == 2:
            players_formatted = f"{player_names[0]} and {player_names[1]}"
        else:
            players_formatted = ", ".join(player_names[:-1]) + f", and {player_names[-1]}"

        # === GROQ Style ===
        if style == "groq":
            red_cards = data.get("teamRedCards", 0)
            intensity = ""

            if red_cards == 1:
                intensity = "Make the commentary dramatic and emotionally engaging."
            elif red_cards == 2:
                intensity = "Make the commentary very dramatic, with high emotion and tension."
            elif red_cards >= 3:
                intensity = (
                    "Make the commentary extremely dramatic, shocking, and intense. "
                    "The tone should reflect the chaos and absurdity of multiple red cards."
                )
            elif red_cards >= 4:
                intensity = (
                    "Use offensive language. "
                )
            else:
                intensity = "Make the commentary emotionally relevant and realistic."

            prompt = (
                f"Generate a football commentary sentence for a red card event.\n"
                f"Team: {team_name}\n"
                f"Dismissed Players: {players_formatted}\n"
                f"Red Cards: {red_cards}\n"
                f"Opponent: {opponent_name}\n"
                f"{intensity}"
            )

            completion = self.client.chat.completions.create(
                model="meta-llama/llama-4-scout-17b-16e-instruct",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.95,
                max_completion_tokens=120,
                top_p=1,
                stream=False,
                stop=None
            )

            return completion.choices[0].message.content.strip()

        # === Static Style Templates ===
        if style == "dramatic":
            return (
                f"RED CARD! How costly might that be for {team_name}? "
                f"{players_formatted} {'has' if len(player_names) == 1 else 'have'} been sent off, and they are down to 10. "
                f"Can {opponent_name} go on and win this now with their numerical advantage?"
            )

        if style == "neutral":
            return (
                f"{team_name} received {red_cards} red card(s). "
                f"{players_formatted} {'was' if len(player_names) == 1 else 'were'} dismissed. "
                f"{opponent_name} now has the numerical edge."
            )

        if style == "short":
            return (
                f"{team_name} is down to 10. {players_formatted} sent off."
            )

        # === Fallback ===
        return f"{team_name} received a red card. {players_formatted} sent off."
