import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="IPL Dashboard", layout="wide")

st.markdown("""
<style>
html, body, [class*="css"] { font-size:13px; }
h1 { font-size:26px !important; }
h2 { font-size:20px !important; }
</style>
""", unsafe_allow_html=True)

st.title("IPL Data Analysis Dashboard")

matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

st.sidebar.header("Filters")
season = st.sidebar.selectbox("Season", sorted(matches['season'].dropna().unique()))
team = st.sidebar.selectbox("Team", sorted(matches['team1'].unique()))

season_matches = matches[matches['season'] == season]
season_ids = season_matches['id']
season_deliveries = deliveries[deliveries['match_id'].isin(season_ids)]
# ---------- KPI METRICS ----------
total_matches = season_matches.shape[0]
total_runs = season_deliveries['total_runs'].sum()
total_sixes = season_deliveries[season_deliveries['batsman_runs'] == 6].shape[0]
total_wickets = season_deliveries[season_deliveries['is_wicket'] == 1].shape[0]

st.markdown("### Season Summary")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Total Matches", f"{total_matches}")
kpi2.metric("Total Runs", f"{total_runs:,}")
kpi3.metric("Total Sixes", f"{total_sixes}")
kpi4.metric("Total Wickets", f"{total_wickets}")

# ---------- Row 1 ----------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Team Wins")
    team_wins = season_matches['winner'].value_counts()
    fig1, ax1 = plt.subplots(figsize=(5,3))
    team_wins.plot(kind='bar', ax=ax1)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig1)

with col2:
    st.subheader("Toss Decision")
    toss = season_matches['toss_decision'].value_counts()
    fig2, ax2 = plt.subplots(figsize=(4,3))
    toss.plot(kind='pie', autopct='%1.0f%%', ax=ax2, textprops={'fontsize':8})
    st.pyplot(fig2)

# ---------- Row 2 ----------
col3, col4 = st.columns(2)

with col3:
    st.subheader("Top Batsmen")
    top_runs = season_deliveries.groupby('batter')['batsman_runs'].sum().sort_values(ascending=False).head(10)
    fig3, ax3 = plt.subplots(figsize=(5,3))
    top_runs.plot(kind='bar', ax=ax3)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig3)

with col4:
    st.subheader("Top Bowlers")
    wickets = season_deliveries[season_deliveries['dismissal_kind'] != "run out"]
    top_bowlers = wickets.groupby('bowler')['is_wicket'].sum().sort_values(ascending=False).head(10)
    fig4, ax4 = plt.subplots(figsize=(5,3))
    top_bowlers.plot(kind='bar', ax=ax4)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig4)

# ---------- Row 3 ----------
col5, col6 = st.columns(2)

with col5:
    st.subheader("Matches by City")
    city_matches = season_matches['city'].value_counts().head(10)
    fig5, ax5 = plt.subplots(figsize=(5,3))
    city_matches.plot(kind='bar', ax=ax5)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig5)

with col6:
    st.subheader("Win Type")
    bat_first = season_matches[season_matches['result'] == 'runs']
    chasing = season_matches[season_matches['result'] == 'wickets']
    win_type = pd.Series({
        "Bat First Wins": len(bat_first),
        "Chasing Wins": len(chasing)
    })
    fig6, ax6 = plt.subplots(figsize=(4,3))
    win_type.plot(kind='pie', autopct='%1.0f%%', ax=ax6, textprops={'fontsize':8})
    st.pyplot(fig6)

# ---------- Row 4 ----------
col7, col8 = st.columns(2)

with col7:
    st.subheader("Runs Per Over")
    runs_per_over = season_deliveries.groupby('over')['total_runs'].mean()
    fig7, ax7 = plt.subplots(figsize=(5,3))
    runs_per_over.plot(ax=ax7)
    plt.xticks(fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig7)

with col8:
    st.subheader("Most Sixes")
    sixes = season_deliveries[season_deliveries['batsman_runs'] == 6]
    top_six = sixes['batter'].value_counts().head(10)
    fig8, ax8 = plt.subplots(figsize=(5,3))
    top_six.plot(kind='bar', ax=ax8)
    plt.xticks(rotation=45, fontsize=8)
    plt.yticks(fontsize=8)
    st.pyplot(fig8)