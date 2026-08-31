from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


MAIN_DIR = Path("../results/club_insights")

def goals_per_game_efficiency():

    # load data
    file_path = MAIN_DIR / "q01_goals_per_game_efficiency.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12,6))

    bars = plt.barh(df['name'], df['avg_goals_per_match'], color='cornflowerblue')

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.02, bar.get_y() + bar.get_height() / 2,
             f"{width:.2f}", va='center', fontsize=10)


    plt.title('Club Goals per Game Efficiency', fontsize=16, weight='bold')
    plt.ylabel('AVG Goals per Match', fontsize=12)
    plt.xlabel('Club Name', fontsize=12)

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def home_away_diff():

    #load data
    file_path = MAIN_DIR / "q02_home_away_diff.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values('home_away_diff', ascending=True)

    plt.figure(figsize=(12, 8))

    y_pos = np.arange(len(df))
    bar_height = 0.35

    plt.barh(y_pos - bar_height / 2, df['avg_home_goals'], height=bar_height, color='navy', label='Home')
    plt.barh(y_pos + bar_height / 2, df['avg_away_goals'], height=bar_height, color='skyblue', label='Away')

    for i, (home, away) in enumerate(zip(df['avg_home_goals'], df['avg_away_goals'])):
        plt.text(home + 0.02, i - bar_height / 2, f"{home:.2f}", va='center', fontsize=9)
        plt.text(home + 0.02, i + bar_height / 2, f"{away:.2f}", va='center', fontsize=9)

    plt.yticks(y_pos, df['name'])
    plt.xlabel('Average Goals per Match', fontsize=12)
    plt.ylabel('Club Name', fontsize=12)
    plt.title('Home vs Away Goals per Game', fontsize=16, weight='bold')
    plt.legend()

    plt.tight_layout()
    plt.show()


def club_performance_consistency():

    #load data
    file_path = MAIN_DIR / "q03_club_performance_consistency.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    sc = plt.scatter(
        df['avg_points'],
        df['consistency_index'],
        s=df['points_range'] * 5,
        c=df['points_range'],
        cmap="coolwarm",
        alpha=0.7,
        edgecolor='k'
    )

    top_clubs = df.nlargest(10, 'consistency_index')

    for _, row in top_clubs.iterrows():
        plt.text(
            row['avg_points'], row['consistency_index'], row['name'],
            fontsize=9, weight='bold', ha='center', va='bottom'
        )

    plt.title("Club Performance Consistency", fontsize=16, weight='bold')
    plt.xlabel("Average Points per Season", fontsize=12)
    plt.ylabel("Consistency Index (Lower = More Consistenct)", fontsize=12)

    cbar = plt.colorbar(sc)
    cbar.set_label("Points Range (Variation per Season)")

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()


def top_players_reliance():

    #load data
    file_path = MAIN_DIR / "q04_top_players_reliance.csv"
    df = pd.read_csv(file_path)

    df['label'] = df['player_name'] + ' (' + df['club_name'] + ')'

    df = df.sort_values('player_dependency_index', ascending=True)

    plt.figure(figsize=(12, 8))

    bars = plt.barh(df["label"], df['player_dependency_index'], color="skyblue")

    for bar, value in zip(bars, df['player_dependency_index']):
        plt.text(value + 0.5,
                 bar.get_y() + bar.get_height() / 2,
                 f"{value:.1f}%",
                 va="center", ha='left', fontsize=9
                 )
    plt.title("Top Player Reliance (Dependency Index)", fontsize=16, weight='bold')
    plt.xlabel("Player's Dependency Index (%)", fontsize=12)
    plt.ylabel("Player (Club)", fontsize=12)

    plt.tight_layout()
    plt.show()


def goal_timing_patterns():

    #load data
    file_path = MAIN_DIR / "q05_goal_timing_patterns.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values('avg_clutch_goals_per_match', ascending=True).reset_index(drop=True)

    periods = ['goals_75_80', 'goals_81_85', 'goals_86_plus']
    colors = ['#a6cee3', '#1f78b4', '#b2df8a']

    plt.figure(figsize=(12, 6))
    bottoms = [0] * len(df)

    for i, period in enumerate(periods):
        plt.barh(df['club_name'], df[period], left=bottoms, color=colors[i], label=period)
        bottoms = [bottoms[j] + df[period].iloc[j] for j in range(len(df))]

    for j, row in df.iterrows():
        total_goals = row['goals_75_80'] + row['goals_81_85'] + row['goals_86_plus']
        plt.text(total_goals, j, f"{row['avg_clutch_goals_per_match']:.2f}", va='center', ha='left', fontsize=9)

    plt.xlabel('Goals', fontsize=12)
    plt.ylabel('Club', fontsize=12)
    plt.title('Goal Timing Patterns per Club', fontsize=16, weight='bold')

    plt.legend(title='Minute Intervals')
    plt.tight_layout()
    plt.show()


def squad_depth_efficiency():

    #load data
    file_path = MAIN_DIR / "q06_squad_depth_efficiency.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values('squad_dependency_index', ascending=True)

    plt.figure(figsize=(12, 6))

    bars = plt.barh(df['club_name'], df['squad_dependency_index'], color='cornflowerblue')

    for i, v in enumerate(df['squad_dependency_index']):
        plt.text(v + 0.5, i, f"{v:.2f}", va='center', fontsize=9)

    plt.xlabel('Squad Dependency Index', fontsize=12)
    plt.ylabel('Club', fontsize=12)
    plt.title('Squad Dependency Index per Club', fontsize=16, weight='bold')

    plt.tight_layout()
    plt.show()


def club_performance_improvement():

    #load data
    file_path = MAIN_DIR / "q07_club_performance_improvement.csv"
    df = pd.read_csv(file_path)

    df = df.dropna(subset=['growth_rate'])

    df_sorted = df.sort_values('growth_rate', ascending=True)

    decliners = df_sorted.head(5)
    improvers = df_sorted.tail(5)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

    decliner_colors = plt.cm.Oranges([0.6 + 0.1 * i for i in range(5)])
    bars_decliner = axes[0].barh(decliners['club_name'], decliners['growth_rate'], color=decliner_colors)
    axes[0].set_title('Top 5 Declining Clubs', fontsize=14)
    for bar in bars_decliner:
        width = bar.get_width()
        y = bar.get_y() + bar.get_height() / 2
        axes[0].text(width + 0.01, y, f"{width:.2f}%", va='center', ha='left', fontsize=9)

    improver_colors = plt.cm.Blues([0.6 + 0.1 * i for i in range(5)])
    bars_improvers = axes[1].barh(improvers['club_name'], improvers['growth_rate'], color=improver_colors)
    axes[1].set_title('Top 5 Improving Clubs', fontsize=14)
    for bar in bars_improvers:
        width = bar.get_width()
        y = bar.get_y() + bar.get_height() / 2
        axes[1].text(width + 0.01, y, f"{width:.2f}%", va='center', ha='left', fontsize=9)

    for ax in axes:
        ax.set_xlabel('Growth Rate (%)')
        ax.grid(axis='x', linestyle='--', alpha=0.5)

    plt.suptitle('Club Performance Growth / Decline', fontsize=16, weight='bold')
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()


if __name__ == '__main__':
    goals_per_game_efficiency()
    home_away_diff()
    club_performance_consistency()
    top_players_reliance()
    goal_timing_patterns()
    squad_depth_efficiency()
    club_performance_improvement()