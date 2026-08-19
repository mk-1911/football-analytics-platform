import matplotlib.pyplot as plt
import pandas as pd

file_path = r"..\..\..\results\match_level_insights\q06_comeback_matches.csv"
df = pd.read_csv(file_path)


# Distribution of Comeback Types

plt.figure(figsize = (7,6))

df['comeback_type'].value_counts().plot(
    kind='bar',
    color=['#1f77b4', '#ff7f0e']
)

plt.title('Distribution of Comeback Types', fontsize=14, weight='bold')
plt.xlabel('Comeback Type', fontsize=12)
plt.ylabel('Number of Matches', fontsize=12)
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Top 10 Biggest Comebacks by Goal Margin

df['goal_margin'] = abs(df['final_home_goals'] - df['final_away_goals'])

top_df = df.sort_values("goal_margin", ascending=False).head(10)

match_label = top_df['home_team'] + " vs " + top_df['away_team']

plt.figure(figsize=(14,8))

colors = top_df['comeback_type'].map({"Home Comeback": "#1f77b4", 'Away Comeback': '#ff7f0e'})

y_pos = range(len(top_df))

plt.barh(y_pos, top_df['final_home_goals'], label="Home Goals", color='#1f77b4')

plt.barh(y_pos, top_df['final_away_goals'], left=top_df['final_home_goals'], label="Away Goals", color='#ff7f0e')


for i, (h, a) in enumerate(zip(top_df['final_home_goals'], top_df['final_away_goals'])):
    if h > 0:
        plt.text(h / 2, i, str(h), va="center", ha="center", color='white', fontsize=10, weight='bold')
    if a > 0:
        plt.text(h + a / 2, i, str(h), va="center", ha="center", color='white', fontsize=10, weight='bold')


plt.yticks(y_pos, match_label, fontsize=10)
plt.xlabel('Final Goals', fontsize=12)
plt.title('Top 10 Biggest Comebacks by Goal Margin', fontsize=16, weight='bold')
plt.legend()
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()