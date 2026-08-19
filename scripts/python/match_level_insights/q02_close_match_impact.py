import matplotlib.pyplot as plt
import pandas as pd

file_path = r"..\..\..\results\match_level_insights\q02_close_match_impact.csv"
df = pd.read_csv(file_path)

plt.figure(figsize = (12,8))

df = df.sort_values('contrib_in_close', ascending=True)

colors = ["seagreen" if i in df.tail(3).index else "lightgray" for i in df.index]
bars = plt.barh(df["name"], df["contrib_in_close"], color=colors)

for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.3, bar.get_y() + bar.get_height() / 2,
             f"{int(width)}", va="center", fontsize=10)

plt.title("Close Match Impact by Player", fontsize=14, weight="bold")
plt.ylabel("Player Name", fontsize=12)
plt.xlabel("Contribution In Close Matches", fontsize=12)


plt.tight_layout()
plt.show()