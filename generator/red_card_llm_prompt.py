def build_prompt(data: dict) -> str:
    team_name = data.get("teamName", "Unknown Team")
    player_names = data.get("dismissedPlayerName", [])
    if isinstance(player_names, str):
        player_names = [player_names]
    opponent_name = data.get("opponentTeamName", "Opponent")
    red_cards = data.get("teamRedCards", "an unknown number of")

    players_str = (
        player_names[0] if len(player_names) == 1
        else " and ".join(player_names) if len(player_names) == 2
        else ", ".join(player_names[:-1]) + f", and {player_names[-1]}"
    )

    return (
        f"Generate a football commentary sentence for a red card event.\n"
        f"Team: {team_name}\n"
        f"Dismissed Players: {players_str}\n"
        f"Red Cards: {red_cards}\n"
        f"Opponent: {opponent_name}\n"
        f"Make it emotionally engaging and suitable for live broadcast."
    )
