List1=["Apple","Orange","Cherry","Yellow","Green","Orange"]
#group element according to the length of element in list
data = {}

for x in List1:
    size= len(x)
    if size not in data:
        data[size] = []
        data[size].append(x)
    else:
        data[size].append(x)

print("groups based on length :")
for x,obj in data.items():
    print(f"Group Of Words With {x} Letter")
    print(obj)
print()
#Add value if not in Dict and keep value unchanged if already their
dic1 = {"a":10, "b":20, "c": 24}
dic2 = {"a":10, "d":20, "c": 24}


for key, val in dic2.items():
    if key not in dic1:
        dic1[key] = val
    else:
        dic1[key] += val

print(f"Merged dict with added value = {dic1}")
print()
#key with Maximum Value
d = {"a":10, "b":20, "c": 24, "d": 24}
INT=[]
ML=[]
for K,V in d.items():
    INT.append(V)
for k,v in d.items():
    if v==max(INT):
        ML.append(k)
print("Keys With Maximum Values =",ML)
print()
#Find common element in two list using sets
List1=["Apple","Orange","Cherry"]
List2=["Yellow","Green","Orange"]
set1=set(List1)
set2=set(List2)
commonV=list(set1&set2)
print(f"Common element in List1 & List2 is {commonV}")
print()
#remove dupicate value from dict
dic1 = {"a":30,"a":10, "b":20, "b": 24,"c":10, "d":20, "d": 24}
rem={}
for key, val in dic1.items():
    if key not in rem:
        rem[key] = val

print (f"Dict without duplicate values = {rem}")
