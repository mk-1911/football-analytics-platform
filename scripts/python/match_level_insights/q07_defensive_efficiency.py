import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.colors as mcolors

file_path = r"..\..\..\results\match_level_insights\q07_defensive_efficiency.csv"
df = pd.read_csv(file_path)

top_df = df.sort_values('defensive_efficiency', ascending=False).head(20)

norm = mcolors.Normalize(vmin=top_df['defensive_efficiency'].min(),
vmax=top_df['defensive_efficiency'].max())

cmap = plt.get_cmap("Blues")

colors = cmap(norm(top_df['defensive_efficiency']))

plt.figure(figsize = (12,6))

bars = plt.barh(top_df["team_name"], top_df['defensive_efficiency'] ,color=colors)

for bar, efficiency, conceded in zip(bars, top_df['defensive_efficiency'], top_df['total_goals_conceded']):
    plt.text(efficiency + 0.005, bar.get_y() + bar.get_height() / 2,
             f"{efficiency:.3f}", va='center', fontsize=9)

plt.title('Top 20 Team by Defensive Efficiency', fontsize=16, weight='bold')
plt.xlabel('Defensive Efficiency', fontsize=12)
plt.ylabel('Teams', fontsize=12)
plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()

