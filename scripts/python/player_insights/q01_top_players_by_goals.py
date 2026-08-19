import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\player_insights\q01_top_players_by_goals.csv"
df = pd.read_csv(file_path)

plt.figure(figsize=(12,6))

plt.bar(df["name"], df["contributions_per_90"], color="skyblue")

plt.xticks(rotation=45, ha="right")

plt.title("Top players by Goals", fontsize=14)
plt.xlabel('Player Name', fontsize=12)
plt.ylabel('Player Contribution Per 90 Minutes', fontsize=12)

plt.tight_layout()
plt.show()
