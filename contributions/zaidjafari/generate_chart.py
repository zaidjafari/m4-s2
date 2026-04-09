import matplotlib.pyplot as plt
import pandas as pd
import os

data = {
    'Category': ['Casual', 'Sports', 'Formal', 'Boots', 'Slippers'],
    'Revenue': [4500, 3200, 2100, 1200, 800]
}
df = pd.DataFrame(data).sort_values(by='Revenue', ascending=True)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(df['Category'], df['Revenue'], color='#2c7bb6')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.set_title('Casual Shoes Drive Most Revenue at Aljafare Shoes', fontsize=14, fontweight='bold')
ax.set_xlabel('Revenue (JOD)')

for bar in bars:
    ax.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2, 
            f'{int(bar.get_width())} JOD', va='center')

plt.tight_layout()
fig.savefig('contributions/zaidjafari/chart.png', dpi=150, bbox_inches='tight')
print("Done! chart.png created.")
