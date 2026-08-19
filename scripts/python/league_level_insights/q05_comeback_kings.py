import matplotlib.pyplot as plt
import pandas as pd

file_path = r"../../../results/league_level_insights/q05_comeback_kings.csv"
df = pd.read_csv(file_path)

plt.figure(figsize = (12,6))

bars = plt.barh(df['team_name'], df['total_comebacks'], color = 'skyblue')

for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.3, bar.get_y() + bar.get_height() / 2, f"{width}", va='center')

plt.title('Total Comebacks by Clubs', fontsize=16, weight='bold')
plt.gca().invert_yaxis()
plt.ylabel('Clubs', fontsize=12)
plt.xlabel('Total Comebacks', fontsize=12)
plt.tight_layout()
plt.show()