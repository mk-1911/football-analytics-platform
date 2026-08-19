import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\club_insights\q05_goal_timing_patterns.csv"
df = pd.read_csv(file_path)

df = df.sort_values('avg_clutch_goals_per_match', ascending=True).reset_index(drop=True)

periods = ['goals_75_80', 'goals_81_85', 'goals_86_plus']
colors = ['#a6cee3', '#1f78b4', '#b2df8a']

plt.figure(figsize=(12,6))
bottoms = [0]*len(df)

for i, period in enumerate(periods):
    plt.barh(df['club_name'], df[period], left=bottoms, color=colors[i], label=period)
    bottoms = [bottoms[j] + df[period].iloc[j] for j in range(len(df))]

for j, row in df.iterrows():
    total_goals = row['goals_75_80'] + row['goals_81_85'] + row['goals_86_plus']
    plt.text(total_goals , j, f"{row['avg_clutch_goals_per_match']:.2f}", va='center', ha='left', fontsize=9)

plt.xlabel('Goals', fontsize=12)
plt.ylabel('Club', fontsize=12)
plt.title('Goal Timing Patterns per Club', fontsize=16, weight='bold')

plt.legend(title='Minute Intervals')
plt.tight_layout()
plt.show()