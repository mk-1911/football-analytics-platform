import matplotlib.pyplot as plt
import pandas as pd
from adjustText import adjust_text

file_path = r"../../../results/league_level_insights/q01_league_standings_overview.csv"
df = pd.read_csv(file_path)

df = df.sort_values(by=['points', 'goal_difference'], ascending=[False, False])

df["Rank"] = range(1, len(df)+1)

top_df = df.head(10)[["Rank", "club_name", "matches_played", "points", "goals_scored", "goals_conceded", "goal_difference"]]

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

df_sorted = df.sort_values(by=["points", "goal_difference", "goals_scored"], ascending=[False, False, False]).head(10)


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