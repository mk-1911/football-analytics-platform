import matplotlib.pyplot as plt
import pandas as pd

file_path = r"../../../results/league_level_insights/q04_competitive_balance_index.csv"
df = pd.read_csv(file_path)
df_sorted = df.sort_values(by='season', ascending=False).reset_index(drop=True)

plt.figure(figsize=(12,6))

plt.plot(df_sorted['season'], df_sorted['points_stddev'], marker='o', color='cornflowerblue', linewidth=2)

plt.xlabel('Points Standard Deviation (Competitive Balance Index)', fontsize=12)
plt.title('Competitive Balance Index by Season', fontsize=16, weight='bold')
plt.ylabel('Season', fontsize=12)

for x, y in zip(df_sorted['season'], df_sorted['points_stddev']):
    plt.text(x, y + 0.1, f"{y:.2f}", ha="center", fontsize=8)


plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()