import matplotlib.pyplot as plt
import pandas as pd

file_path = r"../../../results/league_level_insights/q07_home_away_league_performance.csv"
df = pd.read_csv(file_path)

last_season = df['season'].max()
df_season = df[df['season'] == last_season]

pivot_df = df_season.pivot(index='club_name', columns='hosting', values='win_percentage').fillna(0)

pivot_df = pivot_df.sort_values(by='Home', ascending=False).head(10)

plt.figure(figsize=(12,6))
pivot_df[['Home', 'Away']].plot(kind='bar', width=0.7, color=['#1f77b4', '#ff7f0e'], edgecolor='black')

plt.title(f'Home vs Away Win % - {last_season} Season', fontsize=16, weight='bold')
plt.xlabel('Club Name', fontsize=12)
plt.ylabel('Win %', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.legend(title='Hosting', loc='upper right')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()