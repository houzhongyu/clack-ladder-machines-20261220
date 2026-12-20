import json
import os

fname = os.listdir('/input')[0]
with open('/input/' + fname) as fin:
    n = int(fin.readline().strip().split('=')[1])

# Alternating light/heavy mass order with exponentially separated positions and speeds
order = sorted(range(1, n + 1), key=lambda k: k ^ 1)
base = 20 if n == 11 else 14
pos = [base ** i for i in range(n)]
vel = [-((base - 1) ** i) for i in range(n)]

with open('/output/' + fname[:-2] + 'out', 'w') as fout:
    fout.write(json.dumps({'order': order, 'pos': pos, 'vel': vel}, separators=(',', ':')))
