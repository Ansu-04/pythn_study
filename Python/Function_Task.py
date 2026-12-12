#Sales Greater Than Target Sale
sales=[10000,25000,20000,15000,30000]
def greater_sales(target):
    greater_list=[]
    for x in sales:
        if x>=target:
            greater_list.append(x)
    return (greater_list)
print("Sales Greater Than Targeted Sales =",greater_sales(20000))

#Product Name With Highest Value

def product_name(**products):
    highest_product = max(products, key= products.get)
    return "Highest Product: ", highest_product
print(product_name(Laptop = 30000, Mobile = 25000, keyboards = 2000 ))

#Expense With Lowest Amount
def lowest_expense(**expenses):
    lowest_expense=min(expenses,key=expenses.get)
    return "Lowest Expense Category :",lowest_expense
print(lowest_expense(Travel = 1500, Rent = 5000, Food = 4000))

#Return Pass or Fail With Students Name
def result(**marks):
    result_dict={}
    for x,obj in marks.items():
        if obj>40:
            result = "Pass"
            result_dict[x]=result
        else:
            result = "Fail"
            result_dict[x]=result
    for r,o in result_dict.items():
        print(f"{r} = {o}")       
result(Aman = 50,Niraj = 60,zaid = 40)

#Employee Worked More Than Overtime hours
def overtime_hrs(**overtime):
    employee={}
    for x,y in overtime.items():
        if y>10:
            employee[x]=y
    print(f"Employee With their Extra OverTime Hours")
    for e,o in employee.items():
        print(f"{e}({o}) = {o-10}")
overtime_hrs(Emp1 = 14, Emp2 = 16, Emp3 = 12)

#employees Eligible For Promotion
Emp={
    "Emp1":{
        "Name":"Suresh",
        "Performance_Score":9,
        "Experience":5
        },
    "Emp2":{
        "Name":"Jai",
        "Performance_Score":5,
        "Experience":9
        },
    "Emp3":{
        "Name":"Raj",
        "Performance_Score":9.5,
        "Experience":4
        },
    "Emp4":{
        "Name":"Karan",
        "Performance_Score":8,
        "Experience":7
        }
    }

def promotion(Emp):
    emps = []
    for s,obj in Emp.items():
        if obj["Performance_Score"]>5 and obj["Experience"]>3:
            emps.append(obj["Name"])
    return emps
print (promotion(Emp))


#empsdata(suresh = {"score":5, "exp": 3}, )
