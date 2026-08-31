from adjustText import adjust_text
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

MAIN_DIR = Path("../results/league_level_insights")


def league_standings_overview():

    #load_data
    file_path = MAIN_DIR / "q01_league_standings_overview.csv"
    df = pd.read_csv(file_path)

    df = df.sort_values(by=['points', 'goal_difference'], ascending=[False, False])

    df["Rank"] = range(1, len(df) + 1)

    top_df = df.head(10)[
        ["Rank", "club_name", "matches_played", "points", "goals_scored", "goals_conceded", "goal_difference"]]

    fig, ax = plt.subplots(figsize=(12, 8))
    ax.axis('tight')
    ax.axis('off')

    table_data = top_df.values.tolist()
    column_labels = top_df.columns.tolist()

    table = ax.table(cellText=table_data,
                     colLabels=column_labels,
                     cellLoc='center',
                     loc='center')

    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_facecolor("#4CAF50")
            cell.set_text_props(weight='bold', color="white")
        else:
            cell.set_facecolor('#f9f9f9')

    col_widths = [0.1] * len(column_labels)

    try:
        club_name_idx = column_labels.index('club_name')
        col_widths[club_name_idx] = 0.3
    except ValueError:
        pass

    for (row, col), cell in table.get_celld().items():
        cell.set_width(col_widths[col])

    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.2)

    plt.title("League Standings (Top 10)", fontsize=14, weight='bold')
    plt.tight_layout()
    plt.show()

    # Scatter Plot

    df_sorted = df.sort_values(by=["points", "goal_difference", "goals_scored"], ascending=[False, False, False]).head(
        10)

    plt.figure(figsize=(14, 8))

    scatter = plt.scatter(df_sorted['goals_scored'], df_sorted['points'],
                          s=df_sorted['matches_played'] * 5,
                          c=df_sorted['goal_difference'],
                          cmap="coolwarm", alpha=0.8, edgecolor='w')

    plt.colorbar(scatter, label="Goal Difference")
    plt.xlabel("Goals Scored", fontsize=12)
    plt.ylabel("Points", fontsize=12)
    plt.title("Points vs Goals Scored (Top 10 Clubs)", fontsize=14, weight='bold')
    plt.grid(True, linestyle='--', alpha=0.5)

    texts = []
    for i, row in df_sorted.iterrows():
        plt.text(row["goals_scored"], row["points"], row["club_name"], fontsize=8)

    adjust_text(texts, arrowprops=dict(arrowstyle="-", color="gray", lw=1))

    plt.tight_layout()
    plt.show()

    # Horizontal bar chart

    df_top10 = df.sort_values(by=["points", "goal_difference", "goals_scored"],
                              ascending=[False, False, False]).head(10).reset_index(drop=True)

    plt.figure(figsize=(10, 6))

    bars = plt.barh(y=df_top10.index,
                    width=df_top10["points"],
                    color='cornflowerblue')

    plt.yticks(df_top10.index, df_top10["club_name"], fontsize=11)

    for bar in bars:
        width = bar.get_width()
        plt.text(
            width + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{width}",
            va="center",
            ha="left"
        )

    plt.xlabel('Points', fontsize=12)
    plt.title("Top 10 Clubs by Points", fontsize=16, weight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def dominant_teams_by_season():

    # load_data
    file_path = MAIN_DIR / "q02_dominant_teams_by_season.csv"
    df = pd.read_csv(file_path)

    top_df = (df.groupby("club_name")["win_percentage"].mean()
              .nlargest(10)
              .index)
    df_filtered = df[df["club_name"].isin(top_df)]

    plt.figure(figsize=(12, 6))

    sns.barplot(data=df_filtered, x='season', y='win_percentage', hue='club_name', dodge=True)

    plt.title('Dominant Teams by Season (Win%)', fontsize=16, weight='bold')
    plt.xlabel('Season', fontsize=12)
    plt.ylabel('Win%', fontsize=12)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()


def best_offensive_teams():

    # load_data
    file_path = MAIN_DIR / "q03_best_offensive_teams.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=df,
        x="goals_per_match",
        y="club_name",
        hue="season",
        dodge=False,
        palette='viridis'
    )

    plt.title("Top 10 Offensive Teams (Goals per Match)", fontsize=16, weight='bold')
    plt.xlabel('Goals per Match', fontsize=12)
    plt.ylabel('Club Name', fontsize=12)

    plt.legend(title="Season", bbox_to_anchor=(1.05, 1), loc='upper left')

    plt.tight_layout()
    plt.show()


def competitive_balance_index():

    # load_data
    file_path = MAIN_DIR / "q04_competitive_balance_index.csv"
    df = pd.read_csv(file_path)
    df_sorted = df.sort_values(by='season', ascending=False).reset_index(drop=True)

    plt.figure(figsize=(12, 6))

    plt.plot(df_sorted['season'], df_sorted['points_stddev'], marker='o', color='cornflowerblue', linewidth=2)

    plt.xlabel('Points Standard Deviation (Competitive Balance Index)', fontsize=12)
    plt.title('Competitive Balance Index by Season', fontsize=16, weight='bold')
    plt.ylabel('Season', fontsize=12)

    for x, y in zip(df_sorted['season'], df_sorted['points_stddev']):
        plt.text(x, y + 0.1, f"{y:.2f}", ha="center", fontsize=8)

    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

def comeback_kings():

    # load_data
    file_path = MAIN_DIR / "q05_comeback_kings.csv"
    df = pd.read_csv(file_path)

    plt.figure(figsize=(12, 6))

    bars = plt.barh(df['team_name'], df['total_comebacks'], color='skyblue')

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.3, bar.get_y() + bar.get_height() / 2, f"{width}", va='center')

    plt.title('Total Comebacks by Clubs', fontsize=16, weight='bold')
    plt.gca().invert_yaxis()
    plt.ylabel('Clubs', fontsize=12)
    plt.xlabel('Total Comebacks', fontsize=12)
    plt.tight_layout()
    plt.show()


def toughest_league_season():

    # load_data
    file_path = MAIN_DIR / "q06_toughest_league_season.csv"
    df = pd.read_csv(file_path)

    df_sorted = df[df['avg_goal_margin'] > 0]
    plt.figure(figsize=(10, 6))

    bars = plt.barh(df_sorted["season"].astype(str), df_sorted["avg_goal_margin"], color='cornflowerblue')

    plt.ylabel('Season', fontsize=12)
    plt.xlabel('Average Goal Margin', fontsize=12)
    plt.title('Toughest League Seasons (Lowest Average Goal Margin)', fontsize=16, weight='bold')

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.02, bar.get_y(), f"{width:.2f}", va='center', fontsize=9)

    plt.yticks(df_sorted['season'].astype(str))

    plt.grid(axis='x', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()


def home_away_league_performance():

    # load_data
    file_path = MAIN_DIR / "q07_home_away_league_performance.csv"
    df = pd.read_csv(file_path)

    last_season = df['season'].max()
    df_season = df[df['season'] == last_season]

    pivot_df = df_season.pivot(index='club_name', columns='hosting', values='win_percentage').fillna(0)

    pivot_df = pivot_df.sort_values(by='Home', ascending=False).head(10)

    plt.figure(figsize=(12, 6))
    pivot_df[['Home', 'Away']].plot(kind='bar', width=0.7, color=['#1f77b4', '#ff7f0e'], edgecolor='black')

    plt.title(f'Home vs Away Win % - {last_season} Season', fontsize=16, weight='bold')
    plt.xlabel('Club Name', fontsize=12)
    plt.ylabel('Win %', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Hosting', loc='upper right')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()

def momentum_shift_analysis():

    # load_data
    file_path = MAIN_DIR / "q08_momentum_shift_analysis.csv"
    df = pd.read_csv(file_path)

    df_sorted = df.sort_values(by='comeback_rate', ascending=False)

    norm = plt.Normalize(df['comeback_rate'].min(), df['comeback_rate'].max())

    colors = plt.cm.coolwarm(norm(df['comeback_rate']))

    plt.figure(figsize=(12, 6))

    bars = plt.barh(df_sorted['club_name'], df_sorted['comeback_rate'], color=colors, edgecolor='black')

    plt.xlabel("Comeback Rate (%)", fontsize=12)
    plt.title("Top Comeback Teams - Resilience Under Pressure", fontsize=16, weight='bold')
    plt.gca().invert_yaxis()
    plt.grid(axis='x', linestyle='--', alpha=0.5)

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.5, bar.get_y() + bar.get_height() / 2, f"{width:.2f}%", va='center', fontsize=9)

    plt.tight_layout()
    plt.show()

    # Scatter plot

    plt.figure(figsize=(12, 6))

    scatter = plt.scatter(
        df['avg_response_time'],
        df['comeback_rate'],
        c=df['wins_after_conceding'],
        cmap='plasma',
        s=100,
        alpha=0.8,
        edgecolor='black'
    )

    plt.title("Do Faster Responses Lead to More Comebacks?", fontsize=16, weight='bold')
    plt.xlabel('Average Response Time (mins)', fontsize=12)
    plt.ylabel('Comeback Rate (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)

    cbar = plt.colorbar(scatter)
    cbar.set_label("Wins After Conceding")

    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    league_standings_overview()
    dominant_teams_by_season()
    best_offensive_teams()
    competitive_balance_index()
    comeback_kings()
    toughest_league_season()
    home_away_league_performance()
    momentum_shift_analysis()
    


