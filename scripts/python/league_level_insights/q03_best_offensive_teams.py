import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

file_path = r"../../../results/league_level_insights/q03_best_offensive_teams.csv"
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

