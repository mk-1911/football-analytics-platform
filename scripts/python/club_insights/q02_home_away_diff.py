import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = r"..\..\..\results\club_insights\q02_home_away_diff.csv"
df = pd.read_csv(file_path)

df = df.sort_values('home_away_diff', ascending=True)

plt.figure(figsize=(12,8))

y_pos = np.arange(len(df))
bar_height = 0.35

plt.barh(y_pos - bar_height/2, df['avg_home_goals'], height=bar_height, color='navy', label='Home')
plt.barh(y_pos + bar_height/2, df['avg_away_goals'], height=bar_height, color='skyblue', label='Away')

for i, (home,away) in enumerate(zip(df['avg_home_goals'], df['avg_away_goals'])):
    plt.text(home + 0.02, i - bar_height/2, f"{home:.2f}", va='center', fontsize=9)
    plt.text(home + 0.02, i + bar_height / 2, f"{away:.2f}", va='center', fontsize=9)

plt.yticks(y_pos, df['name'])
plt.xlabel('Average Goals per Match', fontsize=12)
plt.ylabel('Club Name', fontsize=12)
plt.title('Home vs Away Goals per Game', fontsize=16, weight='bold')
plt.legend()

plt.tight_layout()
plt.show()