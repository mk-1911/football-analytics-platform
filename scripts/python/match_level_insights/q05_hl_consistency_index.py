import matplotlib.pyplot as plt
import pandas as pd

file_path = r"..\..\..\results\match_level_insights\q05_hl_consistency_index.csv"
df = pd.read_csv(file_path)


plt.figure(figsize = (12,6))

df_sorted = df.sort_values("consistency_index", ascending = False)

df_top_10 = df_sorted.head(10)

player_club = df_top_10["player_name"] + ' (' + df_top_10['club_name'] + ')'

bars = plt.barh(player_club, df_top_10['consistency_index'], color='seagreen')


for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.01, bar.get_y() + bar.get_height()/2, f"{width:.1f}%", va='center', fontsize=10)


plt.title('Top 10 Club Performance Consistency', fontsize=16, weight='bold')
plt.xlabel("Consistency (%)", fontsize=12)
plt.ylabel("Players", fontsize=12)
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
