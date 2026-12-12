No1=int(input("Enter First Number"))
No2=int(input("Enter Second Number"))
Symbol=input("Operators (+,-,*,/) :")
match(Symbol):
    case '+':
        print(No1+No2)
    case '-':
        print(No1-No2)
    case '*':
        print(No1*No2)
    case '/':
        print(No1/No2)
    case _:
        print("Choose from (+,-,*,/)")
