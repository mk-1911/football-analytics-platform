import pandas as pd
import matplotlib.pyplot as plt

file_path = r"..\..\..\results\club_insights\q06_squad_depth_efficiency.csv"
df = pd.read_csv(file_path)

df = df.sort_values('squad_dependency_index', ascending=True)

plt.figure(figsize=(12,6))

bars = plt.barh(df['club_name'], df['squad_dependency_index'],  color='cornflowerblue')

for i, v in enumerate(df['squad_dependency_index']):
    plt.text(v + 0.5, i, f"{v:.2f}", va='center', fontsize=9)

plt.xlabel('Squad Dependency Index', fontsize=12)
plt.ylabel('Club', fontsize=12)
plt.title('Squad Dependency Index per Club', fontsize=16, weight='bold')

plt.tight_layout()
plt.show()