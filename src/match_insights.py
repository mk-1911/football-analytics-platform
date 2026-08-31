from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.colors as mcolors


MAIN_DIR = Path("../results/match_level_insights")

def most_intense_matches():

    # load data
    file_path = MAIN_DIR / "q01_most_intense_matches.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 6))

    team_name = df['home_team'] + ' vs ' + df['away_team']

    colors = ["tomato" if i == df['total_goals'].idxmax() else "cornflowerblue" for i in df.index]

    bars = plt.barh(team_name, df['total_goals'], color=colors)

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.3, bar.get_y() + bar.get_height() / 2,
                 f"{int(width)}", va='center', fontsize=10)

    plt.title("Most Intense Matches", fontsize=14, weight='bold')
    plt.xlabel("Total Goals", fontsize=12)
    plt.ylabel("Matches (Home vs Away)", fontsize=12)

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()



def close_match_impact():

    #load data
    file_path = MAIN_DIR / "q02_close_match_impact.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    df = df.sort_values('contrib_in_close', ascending=True)

    colors = ["seagreen" if i in df.tail(3).index else "lightgray" for i in df.index]
    bars = plt.barh(df["name"], df["contrib_in_close"], color=colors)

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.3, bar.get_y() + bar.get_height() / 2,
                 f"{int(width)}", va="center", fontsize=10)

    plt.title("Close Match Impact by Player", fontsize=14, weight="bold")
    plt.ylabel("Player Name", fontsize=12)
    plt.xlabel("Contribution In Close Matches", fontsize=12)

    plt.tight_layout()
    plt.show()


def goal_timing_patterns():

    #load data
    file_path = MAIN_DIR / "q03_goal_timing_patterns.csv"
    df = pd.read_csv(file_path)

    periods = ["goals_0_15", "goals_16_30", "goals_31_45", "goals_46_60", "goals_61_75", "goals_76_plus"]

    colors = ["#8dd3c7", "#ffffb3", "#bebada", "#fb8072", "#80b1d3", "#fdb462"]

    df["total_goals"] = df[periods].sum(axis=1)
    df = df.sort_values("total_goals", ascending=True)

    plt.figure(figsize=(12, 8))

    bottoms = np.zeros(len(df))
    for i, period in enumerate(periods):
        plt.barh(df["club_name"], df[period], left=bottoms, color=colors[i],
                 label=period, edgecolor="white")
        bottoms += df[period]

    for i, total in enumerate(df["total_goals"]):
        plt.text(total + 0.3, i, str(int(total)), va="center", fontsize=9, weight="bold", color="black")

    plt.title("Goal Timing Patterns by Club", fontsize=14, weight="bold")
    plt.xlabel("Goals Scored", fontsize=12)
    plt.ylabel("Club", fontsize=12)

    plt.legend(title="Minute Intervals", fontsize=9, bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    plt.show()


def home_away_performance():

    #load data
    file_path = MAIN_DIR / "q04_home_away_performance.csv"
    df = pd.read_csv(file_path)

    x = np.arange(len(df['club']))
    width = 0.35

    plt.figure(figsize=(12, 6))

    plt.bar(x - width / 2, df['avg_scored_home'], width, label="Home", color="#1f77b4")
    plt.bar(x + width / 2, df['avg_scored_away'], width, label="Away", color="#ff7f0e")

    plt.ylabel('Average Goals per Match', fontsize=12)
    plt.xlabel('Club', fontsize=12)
    plt.title('Home vs Away Performance per Club', fontsize=16, weight='bold')

    plt.xticks(x, df['club'], rotation=45, ha='right')
    plt.legend()

    plt.tight_layout()
    plt.show()


def comeback_matches():

    #load data
    file_path = MAIN_DIR / "q05_comeback_matches.csv"
    df = pd.read_csv(file_path)

    # Distribution of Comeback Types

    plt.figure(figsize=(7, 6))

    df['comeback_type'].value_counts().plot(
        kind='bar',
        color=['#1f77b4', '#ff7f0e']
    )

    plt.title('Distribution of Comeback Types', fontsize=14, weight='bold')
    plt.xlabel('Comeback Type', fontsize=12)
    plt.ylabel('Number of Matches', fontsize=12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()

    # Top 10 Biggest Comebacks by Goal Margin

    df['goal_margin'] = abs(df['final_home_goals'] - df['final_away_goals'])

    top_df = df.sort_values("goal_margin", ascending=False).head(10)

    match_label = top_df['home_team'] + " vs " + top_df['away_team']

    plt.figure(figsize=(14, 8))

    colors = top_df['comeback_type'].map({"Home Comeback": "#1f77b4", 'Away Comeback': '#ff7f0e'})

    y_pos = range(len(top_df))

    plt.barh(y_pos, top_df['final_home_goals'], label="Home Goals", color='#1f77b4')

    plt.barh(y_pos, top_df['final_away_goals'], left=top_df['final_home_goals'], label="Away Goals", color='#ff7f0e')

    for i, (h, a) in enumerate(zip(top_df['final_home_goals'], top_df['final_away_goals'])):
        if h > 0:
            plt.text(h / 2, i, str(h), va="center", ha="center", color='white', fontsize=10, weight='bold')
        if a > 0:
            plt.text(h + a / 2, i, str(h), va="center", ha="center", color='white', fontsize=10, weight='bold')

    plt.yticks(y_pos, match_label, fontsize=10)
    plt.xlabel('Final Goals', fontsize=12)
    plt.title('Top 10 Biggest Comebacks by Goal Margin', fontsize=16, weight='bold')
    plt.legend()
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def defensive_efficiency():

    #load data
    file_path = MAIN_DIR / "q06_defensive_efficiency.csv"
    df = pd.read_csv(file_path)

    top_df = df.sort_values('defensive_efficiency', ascending=False).head(20)

    norm = mcolors.Normalize(vmin=top_df['defensive_efficiency'].min(),
                             vmax=top_df['defensive_efficiency'].max())

    cmap = plt.get_cmap("Blues")

    colors = cmap(norm(top_df['defensive_efficiency']))

    plt.figure(figsize=(12, 6))

    bars = plt.barh(top_df["team_name"], top_df['defensive_efficiency'], color=colors)

    for bar, efficiency, conceded in zip(bars, top_df['defensive_efficiency'], top_df['total_goals_conceded']):
        plt.text(efficiency + 0.005, bar.get_y() + bar.get_height() / 2,
                 f"{efficiency:.3f}", va='center', fontsize=9)

    plt.title('Top 20 Team by Defensive Efficiency', fontsize=16, weight='bold')
    plt.xlabel('Defensive Efficiency', fontsize=12)
    plt.ylabel('Teams', fontsize=12)
    plt.gca().invert_yaxis()

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    most_intense_matches()
    close_match_impact()
    goal_timing_patterns()
    home_away_performance()
    comeback_matches()
    defensive_efficiency()