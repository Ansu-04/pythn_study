#Remove Duplicate Data
customer=["Amit","Neha","Amit","Rahul","Neha","Priya"]
def remove_duplicate(*L):
    sets=set(L)
    rem_dup=list(sets)
    return rem_dup
print(remove_duplicate("Amit","Neha","Amit","Rahul","Neha","Priya"))

#Remove extra space And convert to Proper Case
products=[" laptop ","MOUSE"," keyboard ","MONITOR"]
def proper_names(A):
    txt=""
    List=[]
    for x in A:
        txt=x.title()
        txt1=txt.strip()
        List.append(txt1)
    return List
print(proper_names(products))

#Calculate spending
txn=[{"customer" : "Amit","Amount":2500},
     {"customer" : "Neha","Amount":4500},
     {"customer" : "Amit","Amount":3000},
     {"customer" : "Rahul","Amount":1500},
     {"customer" : "Neha","Amount":2000}]
def cal_cost(n):
    Dict={}
    No=0
    Dict1={}
    for x in n:
        No+=1
        Dict[f"C{No+1}"]=x
    for y,z in Dict.items():
        for key,val in z.items():
            print(key,val)
            if key not in Dict1:
                Dict1[key]=val
            else:
                Dict1[key]+=val
                
    print(Dict1)
    print(z)

cal_cost(txn)
