def clean_players_data(df):
    df = df.copy()

    df = df.drop_duplicates()

    df = df[df["Value(in Euro)"].notna()]
    df = df[df["Overall"].notna()]
    df = df[df["Potential"].notna()]
    df = df[df["Age"].notna()]

    df = df[df["Value(in Euro)"] > 0]
    df = df[df["Overall"] > 0]
    df = df[df["Potential"] > 0]

    return df