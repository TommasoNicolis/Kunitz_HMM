import matplotlib.pyplot as plt
from matplotlib.ticker import LogFormatterMathtext
import numpy as np

with open('kunitz_set1.results', 'r') as ff, open('kunitz_set2.results', 'r') as sf:
    set1_mcc_list = []
    set2_mcc_list = []
    for line in ff.readlines():
        if line.startswith('MCC'):
            mcc = line.strip().split()[1]
            set1_mcc_list.append(mcc)
    for line in sf.readlines():
        if line.startswith('MCC'):
            mcc = line.strip().split()[1]
            set2_mcc_list.append(mcc)

set1_mcc_list = [round(float(i),3) for i in set1_mcc_list][::-1]
set2_mcc_list = [round(float(i),3) for i in set2_mcc_list][::-1]

thr_list = np.logspace(-10, -1, 10)
best_ind_1 = np.argmax(set1_mcc_list)
best_ind_2 = np.argmax(set2_mcc_list)

best_thr_1 = thr_list[best_ind_1]
print(best_thr_1)
best_thr_2 = thr_list[best_ind_2]
print(type(best_thr_2))
opt_thr = np.mean([best_thr_1,best_thr_2])
plt.figure()
plt.plot(thr_list, set1_mcc_list, marker = 'd', c='c', label = 'MCC - CV set 1')
plt.plot(thr_list,  set2_mcc_list, marker = 'd', c='orange', label = 'MCC - CV set 2')
plt.axvline(x = opt_thr, color = 'red', linestyle = '--', label = f'Best Threshold = {opt_thr}')
plt.xscale("log")
plt.xticks(10.0 ** np.arange(-10, 0, 1))
plt.gca().xaxis.set_major_formatter(LogFormatterMathtext())
plt.grid(True, which='both', linestyle = '--', alpha = 0.5)
plt.xlabel('E-value Threshold (log scale)')
plt.ylabel('Matthews Correlation Coefficient (MCC)')
plt.title('MCC VS E-value Threshold')
plt.legend(loc = 'lower left', markerfirst = True)

plt.savefig('mccVSeval.png')