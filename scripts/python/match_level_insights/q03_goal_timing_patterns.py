import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

file_path = r"..\..\..\results\match_level_insights\q03_goal_timing_patterns.csv"
df = pd.read_csv(file_path)

periods = ["goals_0_15", "goals_16_30", "goals_31_45", "goals_46_60", "goals_61_75", "goals_76_plus"]

colors = ["#8dd3c7", "#ffffb3", "#bebada", "#fb8072", "#80b1d3", "#fdb462"]

df["total_goals"] = df[periods].sum(axis=1)
df = df.sort_values("total_goals", ascending=True)

plt.figure(figsize = (12,8))

bottoms = np.zeros(len(df))
for i,period in enumerate(periods):
    plt.barh(df["club_name"], df[period], left=bottoms, color=colors[i],
             label=period, edgecolor="white")
    bottoms += df[period]

for i,total in enumerate(df["total_goals"]):
    plt.text(total + 0.3, i, str(int(total)), va="center", fontsize=9, weight="bold", color="black")


plt.title("Goal Timing Patterns by Club", fontsize=14, weight="bold")
plt.xlabel("Goals Scored", fontsize=12)
plt.ylabel("Club", fontsize=12)


plt.legend(title="Minute Intervals", fontsize=9, bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()
