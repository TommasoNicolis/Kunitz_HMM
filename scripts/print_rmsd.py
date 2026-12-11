import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
with open('../data/alignment/structure_alignment.rms_rot', 'r') as f:
    pdb_ids = {}
    with open('../data/description.txt', 'r') as idf:
        for l in idf.readlines():
            if l.startswith('+'):
                pdb_ids[l[1:6]] = None
    lines = f.readlines()
    table = lines[3:26]
    i = 0
    for key, line in zip(pdb_ids, table):
        values = line[6:].strip().split()
        values[i] = 0

        pdb_ids[key] = [float(v) for v in values]
        i += 1

rmsd_df = pd.DataFrame(pdb_ids, index=list(pdb_ids.keys()))
print(rmsd_df.mean().mean())
plt.figure(figsize=(5,5))
sns.heatmap(rmsd_df, cmap="viridis", xticklabels=True, yticklabels=True)
plt.title("Structural Alignment RMSD")
plt.tight_layout()
plt.xticks(rotation=45, fontsize=5)
plt.yticks(rotation=0, fontsize=5)
plt.savefig('../images/rmsd.png')
