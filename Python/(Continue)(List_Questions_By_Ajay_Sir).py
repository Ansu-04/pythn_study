#LIST QUESTIONS
'''
#Find Duplicate
L1=[2,3,4,3,2,6,5,6,6]
Dup=[]
for i in L1:
    if L1.count(i)>1:
        c=i
        Dup.append(c)
        L1.remove(c)

print("Duplicate",Dup)
print("Remove",L1)

#count Frequency
count=L1.count(2)
print(count)
#Common Element In Two List
l1=[2,5,6,8,7,9]
l2=[2,6,8,9,1,3]
l3=[]
for x in l1:
    for y in l2:
        if x==y:
            l3.append(x)
print(l3)
'''
#Prime Numbers
L3=[2,4,7,9,22,55,77,33,44,8]
P=0
Prime=[]
while L3==L3.clear():
    P=L3[0]
    for p in range (2,P):
        if p%P==0:
            Prime.append(p)
            
    L3.pop(0)
print(Prime)
#Multiply All Element
'''
LIST=[1,2,3,4,5,6]
multi=1
for x in LIST:
    multi=multi*x
    
print(multi)
'''
