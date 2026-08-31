from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text


MAIN_DIR = Path("../results/player_insights")

def top_players_by_goals():

    # load data
    file_path = MAIN_DIR / "q01_top_players_by_goals.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 6))

    plt.bar(df["name"], df["contributions_per_90"], color="skyblue")

    plt.xticks(rotation=45, ha="right")

    plt.title("Top players by Goals", fontsize=14)
    plt.xlabel('Player Name', fontsize=12)
    plt.ylabel('Player Contribution Per 90 Minutes', fontsize=12)

    plt.tight_layout()
    plt.show()


def clutch_player_impact():

    #load data
    file_path = MAIN_DIR / "q02_clutch_player_impact.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(10, 6))

    plt.barh(df["name"], df["clutch_per_90"])

    plt.xticks(rotation=45, ha="right")

    plt.title("Top Players by Clutch Impact per 90 Minutes", fontsize=14)
    plt.xlabel('Player Name', fontsize=12)
    plt.ylabel('Clutch Goals per 90', fontsize=12)

    plt.tight_layout()
    plt.show()


def valuable_players_by_performance():

    #load data
    file_path = MAIN_DIR / "q03_valuable_players_by_performance.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    sc = plt.scatter(
        df['avg_value'],
        df['total_contrib'],
        s=df['contrib_per_million'],
        c=df['contrib_per_million'],
        cmap="Blues",
        alpha=0.7,
        edgecolors="k",
    )

    texts = []

    top_players = df.nlargest(10, "contrib_per_million")
    for i, row in top_players.iterrows():
        texts.append(
            plt.text(row['avg_value'], row['total_contrib'], row['name'],
                     fontsize=9, weight='bold', ha='center', va='bottom')
        )

    adjust_text(texts, arrowprops=dict(arrowstyle="->", color='gray', lw=0.5))

    plt.title("Most Valuable Players Relative to Performance", fontsize=16, weight="bold")
    plt.xlabel('Average Market Value (€)', fontsize=12)
    plt.ylabel('Total Contributions (Goals + Assists)', fontsize=12)

    cbar = plt.colorbar(sc)
    cbar.set_label("Contribution per Million")

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()


def impact_of_position():

    #load data
    file_path = MAIN_DIR / "q04_impact_of_position.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values("avg_contrib_per_player", ascending=True)

    y = np.arange(len(df))
    height = 0.4

    fig, ax1 = plt.subplots(figsize=(10, 6))

    ax1.barh(y - height / 2, df["total_contrib"], height=height, color="steelblue", label="Total Contribution")
    ax1.set_xlabel("Total Contributions")
    ax1.set_yticks(y)
    ax1.set_yticklabels(df["position"])

    ax2 = ax1.twiny()
    ax2.barh(y + height / 2, df["avg_contrib_per_player"], height=height, color="lightblue",
             label="Avg Contribution per Player")
    ax2.set_xlabel("Average Contribution per Player")

    fig.suptitle("Contribution by Position: Total vs. Average per Player", fontsize=14, weight="bold")

    ax1.legend(loc="lower right")
    ax2.legend(loc="upper right")

    plt.tight_layout()
    plt.show()


def player_consistency_index():

    #load data
    file_path = MAIN_DIR / "q05_player_consistency_index.csv"
    df = pd.read_csv(file_path)

    top_players = df.nlargest(15, "consistency_index")

    plt.barh(
        top_players['name'],
        top_players['consistency_index'],
        color=plt.cm.Blues(top_players['consistency_index'] / top_players['consistency_index'].max())
    )

    plt.title("Top 15 Most Consistent Players", fontsize=16, weight="bold")
    plt.xlabel('Consistency Index', fontsize=12)

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def tight_player_impact():

    #load data
    file_path = MAIN_DIR / "q06_tight_player_impact.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 8))

    plt.bar(df["name"], df["contrib_per_90"], color="cornflowerblue")
    plt.xticks(rotation=45, ha="right")

    plt.title("Impact by players in Tight Matches", fontsize=14, weight="bold")
    plt.xlabel("Players", fontsize=12)
    plt.ylabel("Contribution by Player per 90", fontsize=12)
    plt.tight_layout()
    plt.show()


def durability_index():

    #load data
    file_path = MAIN_DIR / "q07_durability_index.csv"
    df = pd.read_csv(file_path)

    df_sorted = df.sort_values(by='durability_index', ascending=False)

    plt.figure(figsize=(10, 8))

    plt.barh(df_sorted['name'], df_sorted['durability_index'], color='skyblue')

    plt.title("Top Players by Durability Index", fontsize=14, weight="bold")
    plt.xlabel("Durability Index", fontsize=12)

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    top_players_by_goals()
    clutch_player_impact()
    valuable_players_by_performance()
    impact_of_position()
    player_consistency_index()
    tight_player_impact()
    durability_index()