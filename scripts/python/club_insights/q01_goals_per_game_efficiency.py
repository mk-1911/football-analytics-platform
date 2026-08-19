import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\club_insights\q01_goals_per_game_efficiency.csv"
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
