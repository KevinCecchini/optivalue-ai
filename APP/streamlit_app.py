import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from src.data_cleaning import clean_players_data
from src.scoring import calculate_value_score
from src.similarity import find_similar_players


st.set_page_config(
    page_title="OptiValue AI",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ OptiValue AI — Player Recruitment Engine")
st.subheader("Football Recruitment Intelligence Dashboard")

st.write(
    "A decision intelligence tool to identify undervalued football players "
    "using performance, potential, market value and risk."
)

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "players_fifa23.csv"

df = pd.read_csv(DATA_PATH)
df = clean_players_data(df)
df = calculate_value_score(df)

st.sidebar.header("Filters")

positions = sorted(df["Best Position"].dropna().unique())

selected_positions = st.sidebar.multiselect(
    "Select positions",
    positions,
    default=positions
)

min_overall = st.sidebar.slider("Minimum Overall", 60, 90, 75)
min_potential = st.sidebar.slider("Minimum Potential", 60, 95, 78)
max_age = st.sidebar.slider("Maximum Age", 16, 40, 27)
max_value = st.sidebar.slider("Maximum Value (€M)", 1, 200, 50)

filtered = df[
    (df["Best Position"].isin(selected_positions)) &
    (df["Overall"] >= min_overall) &
    (df["Potential"] >= min_potential) &
    (df["Age"] <= max_age) &
    (df["Value(in Euro)"] > 0) &
    (df["value_m"] <= max_value)
]

filtered = filtered.drop_duplicates(
    subset=["Known As", "Best Position", "Age", "Overall", "Potential"]
)

top_players = filtered.sort_values(
    by="value_score_norm",
    ascending=False
).head(10)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Players analyzed", len(df))
col2.metric("Filtered players", len(filtered))
col3.metric("Top shortlist", len(top_players))

if not top_players.empty:
    col4.metric(
        "Best score",
        f"{top_players['value_score_norm'].max():.1f}/100"
    )
else:
    col4.metric("Best score", "N/A")

st.divider()

display_columns = [
    "Known As",
    "Best Position",
    "Age",
    "Overall",
    "Potential",
    "growth",
    "value_m",
    "age_penalty",
    "risk_factor",
    "value_score_norm",
]

st.subheader("Top 10 Undervalued Players")

if not top_players.empty:

    st.dataframe(
        top_players[display_columns],
        use_container_width=True
    )

    st.subheader("Key Insight")

    best = top_players.iloc[0]

    st.success(
        f"Top opportunity: **{best['Known As']}** ({best['Best Position']}) "
        f"offers strong performance (Overall {best['Overall']}), "
        f"high upside (Potential {best['Potential']}) and a strong "
        f"value profile with score {best['value_score_norm']:.1f}/100."
    )

    st.subheader("Value Score Ranking")

    fig_bar = px.bar(
        top_players.sort_values("value_score_norm"),
        x="value_score_norm",
        y="Known As",
        orientation="h",
        color="Best Position",
        title="Top 10 Players by Value Score",
        labels={
            "value_score_norm": "Value Score (0-100)",
            "Known As": "Player",
            "Best Position": "Position",
        },
        hover_data={
            "Age": True,
            "Overall": True,
            "Potential": True,
            "growth": True,
            "value_m": ":.1f",
        },
    )

    fig_bar.update_layout(
        height=500,
        xaxis_range=[0, 100],
        yaxis_title="",
    )

    st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("Market Value vs Performance")

    chart_data = top_players.copy()
    chart_data["Value_M"] = chart_data["Value(in Euro)"] / 1_000_000

    fig_scatter = px.scatter(
        chart_data,
        x="Value_M",
        y="Overall",
        size="Potential",
        color="Best Position",
        hover_name="Known As",
        hover_data={
            "Age": True,
            "Potential": True,
            "growth": True,
            "value_score_norm": ":.1f",
            "Value_M": ":.1f",
        },
        title="Market Value vs Performance",
        labels={
            "Value_M": "Market Value (€M)",
            "Overall": "Overall Rating",
            "Best Position": "Position",
        },
    )

    fig_scatter.update_layout(height=500)

    st.plotly_chart(fig_scatter, use_container_width=True)

    st.subheader("Scouting Player Card")

    selected_player = st.selectbox(
        "Select a player",
        top_players["Known As"]
    )

    player = top_players[top_players["Known As"] == selected_player].iloc[0]

    if player["value_score_norm"] >= 80:
        recommendation = "High-priority scouting target"
    elif player["value_score_norm"] >= 60:
        recommendation = "Monitor closely"
    else:
        recommendation = "Low-priority target"

    colA, colB, colC, colD = st.columns(4)

    colA.metric("Player", player["Known As"])
    colB.metric("Position", player["Best Position"])
    colC.metric("Age", int(player["Age"]))
    colD.metric("Value Score", f"{player['value_score_norm']:.1f}/100")

    colE, colF, colG, colH = st.columns(4)

    colE.metric("Overall", int(player["Overall"]))
    colF.metric("Potential", int(player["Potential"]))
    colG.metric("Growth", int(player["growth"]))
    colH.metric("Value (€M)", f"{player['value_m']:.1f}")

    st.info(f"Recommendation: **{recommendation}**")

    st.subheader("Export Scouting Report")

    report_data = pd.DataFrame({
        "Player": [player["Known As"]],
        "Position": [player["Best Position"]],
        "Age": [player["Age"]],
        "Overall": [player["Overall"]],
        "Potential": [player["Potential"]],
        "Growth": [player["growth"]],
        "Market Value (€M)": [player["value_m"]],
        "Value Score": [player["value_score_norm"]],
        "Recommendation": [recommendation],
    })

    csv_report = report_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download scouting report as CSV",
        data=csv_report,
        file_name=f"{selected_player}_scouting_report.csv",
        mime="text/csv"
    )

    st.subheader("Why this player?")

    reasons = []

    if player["growth"] >= 5:
        reasons.append("High growth potential")

    if player["value_score_norm"] >= 80:
        reasons.append("Excellent value score")

    if 18 <= player["Age"] <= 25:
        reasons.append("Optimal development age")

    if player["value_m"] <= 20:
        reasons.append("Affordable market value")

    if player["Potential"] >= 80:
        reasons.append("Strong future ceiling")

    if player["Overall"] >= 75:
        reasons.append("Ready to contribute at a competitive level")

    if not reasons:
        reasons.append("Balanced profile across performance, potential and cost")

    for reason in reasons:
        st.write(f"- {reason}")

    st.subheader("Player Profile Radar")

    radar_data = pd.DataFrame({
        "Metric": [
            "Overall",
            "Potential",
            "Growth",
            "Value Score"
        ],
        "Score": [
            player["Overall"],
            player["Potential"],
            min(player["growth"] * 10, 100),
            player["value_score_norm"]
        ]
    })

    fig_radar = px.line_polar(
        radar_data,
        r="Score",
        theta="Metric",
        line_close=True,
        title=f"Player Profile Radar — {selected_player}",
        range_r=[0, 100]
    )

    fig_radar.update_traces(fill="toself")

    fig_radar.update_layout(
        height=500,
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        )
    )

    st.plotly_chart(fig_radar, use_container_width=True)

    st.subheader("Similar Players")

    similar_players = find_similar_players(
        filtered,
        selected_player,
        top_n=5
    )

    if not similar_players.empty:
        similarity_columns = [
            "Known As",
            "Best Position",
            "Age",
            "Overall",
            "Potential",
            "growth",
            "value_m",
            "value_score_norm",
            "similarity_score",
        ]

        st.dataframe(
            similar_players[similarity_columns],
            use_container_width=True
        )

        fig_similarity = px.bar(
            similar_players.sort_values("similarity_score"),
            x="similarity_score",
            y="Known As",
            orientation="h",
            color="Best Position",
            title=f"Most Similar Players to {selected_player}",
            labels={
                "similarity_score": "Similarity Score",
                "Known As": "Player",
                "Best Position": "Position",
            },
            hover_data={
                "Age": True,
                "Overall": True,
                "Potential": True,
                "growth": True,
                "value_m": ":.1f",
                "value_score_norm": ":.1f",
            },
        )

        fig_similarity.update_layout(
            height=400,
            xaxis_range=[0, 1],
            yaxis_title="",
        )

        st.plotly_chart(fig_similarity, use_container_width=True)

    else:
        st.warning("No similar players found with the current filters.")

else:
    st.warning("No players match the selected filters.")

st.subheader("Model Logic")

st.markdown(
    """
    The model ranks players by combining:

    - Performance
    - Potential
    - Growth
    - Market value
    - Age risk
    - Development risk
    - Position-specific scoring weights

    The score is normalized from 0 to 100.

    The scouting report export allows each selected player profile to be
    downloaded as a CSV file.

    The radar chart summarizes the selected player's profile across overall
    quality, potential, growth and value score.

    The similarity engine compares players in the same position using age,
    overall rating, potential, growth, market value and value score.

    The decision logic explains why each selected player may be relevant as a
    scouting target.
    """
)