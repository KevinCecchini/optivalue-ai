from src.feature_engineering import create_player_features


def get_position_weights(position):
    """
    Return scoring weights based on player position.

    Attackers: more weight on potential and growth.
    Midfielders: balanced profile.
    Defenders: more weight on current reliability.
    Goalkeepers: more weight on current performance and lower growth dependency.
    """

    attackers = ["ST", "CF", "LW", "RW", "LF", "RF"]
    midfielders = ["CM", "CDM", "CAM", "LM", "RM"]
    defenders = ["CB", "LB", "RB", "LWB", "RWB"]
    goalkeepers = ["GK"]

    if position in attackers:
        return {
            "overall": 0.35,
            "potential": 0.35,
            "growth": 0.30,
        }

    if position in midfielders:
        return {
            "overall": 0.40,
            "potential": 0.30,
            "growth": 0.30,
        }

    if position in defenders:
        return {
            "overall": 0.50,
            "potential": 0.30,
            "growth": 0.20,
        }

    if position in goalkeepers:
        return {
            "overall": 0.55,
            "potential": 0.30,
            "growth": 0.15,
        }

    return {
        "overall": 0.40,
        "potential": 0.30,
        "growth": 0.30,
    }


def calculate_value_score(df):
    """
    Calculate a role-aware Value Score for each player.

    The score combines:
    - current performance
    - future potential
    - growth margin
    - market value
    - age-related risk
    - growth-related risk
    - position-specific weights

    It also creates a normalized score from 0 to 100.
    """

    df = df.copy()

    df = create_player_features(df)

    # Avoid division by zero
    df["value_m"] = df["value_m"].replace(0, 0.1)

    raw_scores = []

    for _, row in df.iterrows():
        weights = get_position_weights(row["Best Position"])

        performance_component = (
            row["Overall"] * weights["overall"]
            + row["Potential"] * weights["potential"]
            + row["growth"] * weights["growth"]
        )

        risk_adjusted_score = performance_component / (
            row["value_m"] * (1 + row["age_penalty"] + row["risk_factor"])
        )

        raw_scores.append(risk_adjusted_score)

    df["value_score"] = raw_scores

    # Normalize score from 0 to 100
    min_score = df["value_score"].min()
    max_score = df["value_score"].max()

    if max_score != min_score:
        df["value_score_norm"] = (
            100 * (df["value_score"] - min_score) / (max_score - min_score)
        )
    else:
        df["value_score_norm"] = 0

    return df