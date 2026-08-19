import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\player_insights\q02_clutch_player_impact.csv"
df = pd.read_csv(file_path)

plt.figure(figsize=(10,6))

plt.barh(df["name"], df["clutch_per_90"])

plt.xticks(rotation=45, ha="right")

plt.title("Top Players by Clutch Impact per 90 Minutes", fontsize=14)
plt.xlabel('Player Name', fontsize=12)
plt.ylabel('Clutch Goals per 90', fontsize=12)

plt.tight_layout()
plt.show()
