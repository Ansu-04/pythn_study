def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

a=int(input("No1 :"))
exp=input("Enter Exprission :")
b=int(input("No2 :"))
match exp:
    case "+":
        print(f"your answer is {add(a,b)}")
    case "-":
        print(f"your answer is {sub(a,b)}")
    case "*":
        print(f"your answer is {mul(a,b)}")
    case "/":
        print(f"your answer is {div(a,b)}")
