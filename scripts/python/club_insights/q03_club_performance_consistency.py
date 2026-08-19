import matplotlib.pyplot as plt
import pandas as pd

file_path = r"..\..\..\results\club_insights\q03_club_performance_consistency.csv"
df = pd.read_csv(file_path)

plt.figure(figsize=(12,8))

sc = plt.scatter(
    df['avg_points'],
    df['consistency_index'],
    s=df['points_range'] * 5,
    c=df['points_range'],
    cmap="coolwarm",
    alpha=0.7,
    edgecolor='k'
)

top_clubs = df.nlargest(10, 'consistency_index')

for _, row in top_clubs.iterrows():
    plt.text(
        row['avg_points'], row['consistency_index'], row['name'],
        fontsize=9, weight='bold', ha='center', va='bottom'
    )

plt.title("Club Performance Consistency", fontsize=16, weight='bold')
plt.xlabel("Average Points per Season", fontsize=12)
plt.ylabel("Consistency Index (Lower = More Consistenct)", fontsize=12)

cbar = plt.colorbar(sc)
cbar.set_label("Points Range (Variation per Season)")

plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()