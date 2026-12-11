import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm

TP = 394
TN = 575674
FP = 4
FN  = 1
cm  = np.array([
    [TN, FP],
    [FN, TP]
])

plt.figure(figsize=(6, 5))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    norm  = LogNorm(vmin=1, vmax=cm.max()),
    xticklabels=["Negative", "Positive"],
    yticklabels=["Negative", "Positive"],
    linewidths=0.5,
    linecolor="black"
)

plt.xlabel("Predicted class")
plt.ylabel("Actual class")
plt.title("Confusion Matrix")
plt.tight_layout()
plt.savefig('../images/conf_matrix.png')