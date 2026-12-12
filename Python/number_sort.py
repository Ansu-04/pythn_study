def sort(*n):
    a = list(n)
    asc = []
    for x in range(len(a)):
        small = min(a)
        asc.append(small)
        a.remove(small)
        print(small)
    print('sorted number = ',asc)

sort(21,98,15,68,24,90)
