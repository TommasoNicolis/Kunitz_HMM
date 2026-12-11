
with open('../test/kunitz_negatives.match', 'r') as fh:
    rows = []
    for line in fh.readlines():
        row = line.split()
        row[1] = float(row[1])
        rows.append(row)
rows.sort(key=lambda row : row[1])

with open('../test/negative_sorted.match', 'w') as otf:
    for line in rows:
        line[1] = str(line[1])
        otf.write('\t'.join(line))
        otf.write('\n')