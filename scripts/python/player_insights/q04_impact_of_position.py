import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = r"..\..\..\results\player_insights\q04_impact_of_position.csv"
df = pd.read_csv(file_path)

df = df.sort_values("avg_contrib_per_player", ascending=True)

y = np.arange(len(df))
height = 0.4

fig, ax1 = plt.subplots(figsize=(10,6))

ax1.barh(y - height/2, df["total_contrib"], height=height, color="steelblue", label="Total Contribution")
ax1.set_xlabel("Total Contributions")
ax1.set_yticks(y)
ax1.set_yticklabels(df["position"])


ax2 = ax1.twiny()
ax2.barh(y + height/2, df["avg_contrib_per_player"], height=height, color="lightblue", label="Avg Contribution per Player")
ax2.set_xlabel("Average Contribution per Player")

fig.suptitle("Contribution by Position: Total vs. Average per Player", fontsize=14, weight="bold")

ax1.legend(loc="lower right")
ax2.legend(loc="upper right")

plt.tight_layout()
plt.show()


