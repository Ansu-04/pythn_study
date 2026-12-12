#Calculate spending
txn=[{"customer" : "Amit","Amount":2500},
     {"customer" : "Neha","Amount":4500},
     {"customer" : "Amit","Amount":3000},
     {"customer" : "Rahul","Amount":1500},
     {"customer" : "Neha","Amount":2000}]
def cal_cost(n):
    Dict1={}
    for x in n:
        cust = x["customer"]
        amnt = x["Amount"]
        print(cust)
        if cust in Dict1:
            Dict1[cust]+= amnt
           
        else:
            Dict1[cust]=amnt           
    return(Dict1)
    

