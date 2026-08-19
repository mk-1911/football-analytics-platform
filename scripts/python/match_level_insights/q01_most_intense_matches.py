import matplotlib.pyplot as plt
import pandas as pd

file_path = r"..\..\..\results\match_level_insights\q01_most_intense_matches.csv"
df = pd.read_csv(file_path)

plt.figure(figsize = (12,6))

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