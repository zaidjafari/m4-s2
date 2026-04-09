import matplotlib.pyplot as plt
from pathlib import Path

labels = ["Yes", "No"]
avg_gpa = [3.4, 2.8]

output_path = Path("contributions/YOUR-GITHUB-USERNAME/chart.png")

plt.figure(figsize=(8, 6))
bars = plt.bar(labels, avg_gpa)

plt.title("Students with internships have a higher average GPA")
plt.xlabel("Internship Status")
plt.ylabel("Average GPA")

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 0.02, f"{height:.2f}", ha="center")

plt.savefig(output_path, dpi=150, bbox_inches="tight")
plt.show()