import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\player_insights\q06_tight_player_impact.csv"
df = pd.read_csv(file_path)

plt.figure(figsize = (12,8))

plt.bar(df["name"], df["contrib_per_90"], color="cornflowerblue")
plt.xticks(rotation = 45, ha="right")

plt.title("Impact by players in Tight Matches", fontsize=14, weight="bold")
plt.xlabel("Players", fontsize=12)
plt.ylabel("Contribution by Player per 90", fontsize=12)
plt.tight_layout()
plt.show()