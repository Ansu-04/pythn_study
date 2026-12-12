from numpy import random as r
import numpy as np

count = [[],[],[],[],[],[]]
for x in range(101):
    n = r.choice([1,2,3,4,5,6])
    if n == 1:
        count[0].append(int(n))
    if n == 2:
        count[1].append(int(n))
    if n == 3:
        count[2].append(int(n))
    if n == 4:
        count[3].append(int(n))
    if n == 5:
        count[4].append(int(n))
    if n == 6:
        count[5].append(int(n))

print(f'''1 comes {len(count[0])}
2 comes {len(count[1])}
3 comes {len(count[2])}
4 comes {len(count[3])}
5 comes {len(count[4])}
6 comes {len(count[5])}''')
print(count)
