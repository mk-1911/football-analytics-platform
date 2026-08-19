import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\club_insights\q07_club_performance_improvement.csv"
df = pd.read_csv(file_path)

df = df.dropna(subset=['growth_rate'])

df_sorted = df.sort_values('growth_rate', ascending=True)

decliners = df_sorted.head(5)
improvers = df_sorted.tail(5)


fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

decliner_colors = plt.cm.Oranges([0.6 + 0.1*i for i in range(5)])
bars_decliner = axes[0].barh(decliners['club_name'], decliners['growth_rate'], color=decliner_colors)
axes[0].set_title('Top 5 Declining Clubs', fontsize=14)
for bar in bars_decliner:
    width = bar.get_width()
    y = bar.get_y() + bar.get_height() / 2
    axes[0].text(width + 0.01, y, f"{width:.2f}%", va='center', ha='left', fontsize=9)

improver_colors = plt.cm.Blues([0.6 + 0.1*i for i in range(5)])
bars_improvers = axes[1].barh(improvers['club_name'], improvers['growth_rate'], color=improver_colors)
axes[1].set_title('Top 5 Improving Clubs', fontsize=14)
for bar in bars_improvers:
    width = bar.get_width()
    y = bar.get_y() + bar.get_height() / 2
    axes[1].text(width + 0.01, y, f"{width:.2f}%", va='center', ha='left', fontsize=9)

for ax in axes:
    ax.set_xlabel('Growth Rate (%)')
    ax.grid(axis='x', linestyle='--', alpha=0.5)


plt.suptitle('Club Performance Growth / Decline', fontsize=16, weight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()