import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

file_path = r"../../../results/league_level_insights/q02_dominant_teams_by_season.csv"
df = pd.read_csv(file_path)

top_df = (df.groupby("club_name")["win_percentage"].mean()
          .nlargest(10)
          .index)
df_filtered = df[df["club_name"].isin(top_df)]

plt.figure(figsize = (12,6))

sns.barplot(data=df_filtered, x='season', y='win_percentage', hue='club_name', dodge=True)

plt.title('Dominant Teams by Season (Win%)', fontsize=16, weight='bold')
plt.xlabel('Season', fontsize=12)
plt.ylabel('Win%', fontsize=12)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
