#Result System
marks = [78,45,90,34,88,76,23]
print("RESULT SYSTEM --")
print()
print(f"Total Marks = {sum(marks)}")
print(f"Average marks = {sum(marks)/len(marks)}")
Pass=[]
Fail=[]
for p in marks:
    if p>40:
        Pass.append(p)
    else:
        Fail.append(p)
print(f"No Of Students Passed = {len(Pass)}")
print(f"No Of Students Failed = {len(Fail)}")
print(f"Highest Marks = {max(marks)}")
print()
#Cart System
prices = [129,340,450,220,150]
print("CART SYSTEM --")
print()
print(f"Total Bill = {sum(prices)}")
print(f"Most Expensive Item = {max(prices)}")
print(f"Cheapest Item = {min(prices)}")
Count=[]
for c in prices:
    if c>200:
        Count.append(c)
print(f"Item That Cost More Than 200s = {len(Count)} ")
