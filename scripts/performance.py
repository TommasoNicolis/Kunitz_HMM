import sys
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, accuracy_score, recall_score, matthews_corrcoef, precision_score, ConfusionMatrixDisplay
import pandas as pd
import matplotlib.pyplot as plt
def get_data(file_name):
    preds = []
    skipped = 0
    with open(file_name, 'r') as fh:
        for line_num, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            v = line.split()
            try:
                e_value = float(v[1])
                real_class = int(v[2])
                preds.append((e_value, real_class))
            except (IndexError, ValueError):
                skipped += 1
                if skipped <= 5:
                    print("Warning: Skipping bad line {}: {}".format(line_num, line))

    print("Successfully loaded {} predictions.".format(len(preds)))
    if skipped > 0:
        print("Skipped {} bad lines.".format(skipped))
    return preds
def predict(data, threshold):
    pred_class = []
    for e_value, real_class in data:
        pred_class.append(1 if e_value<= threshold else 0)
    return pred_class

def get_performance(cm, y_real, y_pred):
    tn, fp, fn, tp = cm.ravel()
    accuracy = accuracy_score(y_real, y_pred)
    precision = precision_score(y_real, y_pred)
    recall = recall_score(y_real, y_pred)
    specificity = recall_score(y_real, y_pred, pos_label=0)
    f1 = f1_score(y_real, y_pred)
    mcc = matthews_corrcoef(y_real,y_pred)
    metrics = pd.Series([accuracy, precision, recall, specificity, f1, mcc], index=["Accuracy", "Precision", "Recall", "Specificity", "F1", "MCC"])
    return metrics


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 performance.py <file> <threshold>")
        sys.exit(1)

    file_name = sys.argv[1]
    threshold = float(sys.argv[2])

    data = get_data(file_name)
    y_real = [i[1] for i in data]
    y_pred = predict(data, threshold)
    conf_matrix = confusion_matrix(y_real, y_pred)
    metrics = get_performance(conf_matrix, y_real, y_pred)
    print(f"\nThreshold : {threshold}\n")
    print("        Real Neg  | Real Pos")
    print("          ================")
    print(f"Pred Neg | {conf_matrix[0][0]} |  {conf_matrix[0][1]}  |\nPred Pos | {conf_matrix[1][0]}      | {conf_matrix[1][1]} |")

    print("\nMetrics:")
    print(metrics)
