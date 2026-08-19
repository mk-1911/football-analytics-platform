import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\player_insights\q05_player_consistency_index.csv"
df = pd.read_csv(file_path)


top_players = df.nlargest(15, "consistency_index")

plt.barh(
    top_players['name'],
    top_players['consistency_index'],
    color=plt.cm.Blues(top_players['consistency_index'] / top_players['consistency_index'].max())
)



plt.title("Top 15 Most Consistent Players", fontsize=16, weight="bold")
plt.xlabel('Consistency Index', fontsize=12)


plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()
