def create_player_features(df):
    df = df.copy()

    df["growth"] = df["Potential"] - df["Overall"]
    df["value_m"] = df["Value(in Euro)"] / 1_000_000
    df["age_penalty"] = df["Age"] / 40
    df["risk_factor"] = 1 / (df["growth"] + 1)

    return df