import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler


def find_similar_players(df, player_name, top_n=5):
    """
    Find players similar to the selected player using numerical features.
    """

    features = [
        "Age",
        "Overall",
        "Potential",
        "growth",
        "value_m",
        "value_score_norm",
    ]

    data = df.copy()

    data = data.dropna(subset=features + ["Known As", "Best Position"])

    selected_player = data[data["Known As"] == player_name]

    if selected_player.empty:
        return pd.DataFrame()

    selected_position = selected_player.iloc[0]["Best Position"]

    # Compare only players in the same position
    position_pool = data[data["Best Position"] == selected_position].copy()

    if len(position_pool) <= 1:
        return pd.DataFrame()

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(position_pool[features])

    similarity_matrix = cosine_similarity(scaled_features)

    selected_index = position_pool[
        position_pool["Known As"] == player_name
    ].index[0]

    selected_position_index = position_pool.index.get_loc(selected_index)

    position_pool["similarity_score"] = similarity_matrix[selected_position_index]

    similar_players = position_pool[
        position_pool["Known As"] != player_name
    ].sort_values(
        by="similarity_score",
        ascending=False
    ).head(top_n)

    return similar_players