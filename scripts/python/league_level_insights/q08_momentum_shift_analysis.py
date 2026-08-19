import matplotlib.pyplot as plt
import pandas as pd


file_path = r"../../../results/league_level_insights/q08_momentum_shift_analysis.csv"
df = pd.read_csv(file_path)

df_sorted = df.sort_values(by='comeback_rate', ascending=False)

norm = plt.Normalize(df['comeback_rate'].min(), df['comeback_rate'].max())

colors = plt.cm.coolwarm(norm(df['comeback_rate']))

plt.figure(figsize=(12,6))

bars = plt.barh(df_sorted['club_name'], df_sorted['comeback_rate'], color=colors, edgecolor='black')

plt.xlabel("Comeback Rate (%)", fontsize=12)
plt.title("Top Comeback Teams - Resilience Under Pressure", fontsize=16, weight='bold')
plt.gca().invert_yaxis()
plt.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.5, bar.get_y() + bar.get_height() / 2, f"{width:.2f}%", va='center', fontsize=9)

plt.tight_layout()
plt.show()


#Scatter plot

plt.figure(figsize=(12,6))

scatter = plt.scatter(
    df['avg_response_time'],
    df['comeback_rate'],
    c=df['wins_after_conceding'],
    cmap='plasma',
    s=100,
    alpha=0.8,
    edgecolor='black'
)

plt.title("Do Faster Responses Lead to More Comebacks?", fontsize=16, weight='bold')
plt.xlabel('Average Response Time (mins)', fontsize=12)
plt.ylabel('Comeback Rate (%)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)

cbar = plt.colorbar(scatter)
cbar.set_label("Wins After Conceding")

plt.tight_layout()
plt.show()