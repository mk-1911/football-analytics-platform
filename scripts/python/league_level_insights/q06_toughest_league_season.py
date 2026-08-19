import matplotlib.pyplot as plt
import pandas as pd

file_path = r"../../../results/league_level_insights/q06_toughest_league_season.csv"
df = pd.read_csv(file_path)

df_sorted = df[df['avg_goal_margin'] > 0]
plt.figure(figsize=(10,6))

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