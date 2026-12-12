# loop

# sum

Num=int(input("Enter Number : "))

Numtotal = 0
for i in range(1,Num+1,1):
    Numtotal+=i
print("Sum of No. From 1 to",Num,"Is : ",Numtotal)

# Even or Odd
Num1=int(input("Enter Number ( even or odd ) : "))

EvenCount = 0
OddCount = 0
for Num1 in range (1,Num1):
    if Num1%2 != 0:
        EvenCount+=1
    else:
        OddCount+=1
print(EvenCount)
print(OddCount)

# find Factorial

Num2=int(input("Enter Number For Factorial : "))
Factor = 1

for Num2 in range (1,Num2+1):
    Factor*=Num2
print ("Your Factor For No.",Num2,"Is :",
       Factor)
