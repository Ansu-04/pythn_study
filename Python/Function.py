#functions
#
names=input("Enter your Name :")
def greetings(names):
    print(f"hello {names} ")
greetings(names)
#
Num=int(input("Enter Number (Odd or Even):"))
def check_even_odd(Num):
    if Num%2!=0:
        print("Your Number Is Odd")
    else:
        print("Your Number is Even")
check_even_odd(Num)
#
n=int(input("Enter Number (Multiplication) :"))

def table(n):
    for x in range(1,n+1):
        print(f"{n}x{x}={n*x}")
table("6")
