import pandas as pd
import matplotlib.pyplot as plt
from adjustText import adjust_text

file_path = r"..\..\..\results\player_insights\q03_valuable_players_by_performance.csv"
df = pd.read_csv(file_path)

plt.figure(figsize=(12,8))

sc = plt.scatter(
    df['avg_value'],
    df['total_contrib'],
    s=df['contrib_per_million'],
    c=df['contrib_per_million'],
    cmap="Blues",
    alpha=0.7,
    edgecolors="k",
)

texts = []

top_players = df.nlargest(10, "contrib_per_million")
for i, row in top_players.iterrows():
    texts.append(
        plt.text(row['avg_value'], row['total_contrib'], row['name'],
             fontsize=9, weight='bold', ha='center', va='bottom')
    )

adjust_text(texts, arrowprops=dict(arrowstyle="->", color='gray', lw=0.5))

plt.title("Most Valuable Players Relative to Performance", fontsize=16, weight="bold")
plt.xlabel('Average Market Value (€)', fontsize=12)
plt.ylabel('Total Contributions (Goals + Assists)', fontsize=12)

cbar = plt.colorbar(sc)
cbar.set_label("Contribution per Million")

plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
