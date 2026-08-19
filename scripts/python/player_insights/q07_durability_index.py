import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\player_insights\q07_durability_index.csv"
df = pd.read_csv(file_path)

df_sorted = df.sort_values(by='durability_index', ascending=False)

plt.figure(figsize = (10,8))

plt.barh(df_sorted['name'], df_sorted['durability_index'], color='skyblue')

plt.title("Top Players by Durability Index", fontsize=14, weight="bold")
plt.xlabel("Durability Index", fontsize=12)

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()