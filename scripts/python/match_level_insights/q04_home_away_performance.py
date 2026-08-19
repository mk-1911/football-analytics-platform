import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

file_path = r"..\..\..\results\match_level_insights\q04_home_away_performance.csv"
df = pd.read_csv(file_path)

x = np.arange(len(df['club']))
width = 0.35

plt.figure(figsize = (12,6))

plt.bar(x - width/2, df['avg_scored_home'], width, label="Home", color="#1f77b4")
plt.bar(x + width/2, df['avg_scored_away'], width, label="Away", color="#ff7f0e")

plt.ylabel('Average Goals per Match', fontsize=12)
plt.xlabel('Club', fontsize=12)
plt.title('Home vs Away Performance per Club', fontsize=16, weight='bold')

plt.xticks(x, df['club'], rotation=45, ha='right')
plt.legend()

plt.tight_layout()
plt.show()