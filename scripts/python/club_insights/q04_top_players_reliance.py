import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\club_insights\q04_top_players_reliance.csv"
df = pd.read_csv(file_path)

df['label'] = df['player_name'] + ' (' + df['club_name'] + ')'

df = df.sort_values('player_dependency_index', ascending=True)

plt.figure(figsize=(12,8))

bars = plt.barh(df["label"], df['player_dependency_index'], color="skyblue")

for bar, value in zip(bars, df['player_dependency_index']):
    plt.text(value + 0.5,
             bar.get_y() + bar.get_height()/2,
             f"{value:.1f}%",
             va="center", ha='left', fontsize=9
             )
plt.title("Top Player Reliance (Dependency Index)", fontsize=16, weight='bold')
plt.xlabel("Player's Dependency Index (%)", fontsize=12)
plt.ylabel("Player (Club)", fontsize=12)

plt.tight_layout()
plt.show()