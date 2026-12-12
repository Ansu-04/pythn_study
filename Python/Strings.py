# Length And Slice String

txt=input("Enter Text : ")
Start=int(input("Enter From Where You Want To Start : "))
Stop=int(input("Enter Till You want To Stop : "))

print("Length Of Your Text Is : ",len(txt))
print(txt[Start-1:Stop+1])#Start And Stop

# Modify String (upper ,lower ,strip ,replace ,split )

text=input("Enter The Text : ")
print("Here Is Your Text In Upper Format :",text.upper(),":")
print("Here Is Your Text In Lower Format :",text.lower(),":")
print("Here Is Your Text With No WhiteSpace :",text.strip(),":")
Remove=input("Enter Words You Want To Remove From The Given Text : ")
Replace=input("Enter Words You Want To Replace With From The Given Text : ")
print("Here Is Your ModiFied Word : ",text.replace(Remove,Replace),":")

# Format String

FName=input("Enter Your First Name : ")
LName=input("Enter Your Last Name : ")
Age=int(input("Enter Your Age : "))
FullName=FName+" "+LName
txtN=f"Your Name Is {FullName}"
txtA=f"You Are {Age} Year Old"
print(txtN)
print(txtA)
