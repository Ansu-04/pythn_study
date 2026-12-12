# Reverse Count                                                   
'''
No1=int(input("Enter Number(Reverse Order): "))
Rev=No1+1 
for i in range (1,No1+1):
    Rev-=1
    print(Rev)
'''
# Palindrome
'''
No2=int(input("Enter Your NumberFor Palindrome Check): "))

for x in range (1):
    if No2/No2==1:
        print("Your Number Is",No2,"(It's a Palindrome Number)")
    else:
        print("Your Number Is",No2,"(It's Not a Palindrome Number)")
'''
# Factorial
'''
No3=int(input("Enter Your Number(For Factorial): "))
tot3=No3+1
tot=1
for f in range (1,No3+1):
    tot3-=1
    tot*=f
    print (No3,"x",tot3,"=",No3*tot3)
print(tot)
'''
No3=int(input("Enter Your Number(For Factorial): "))
fact = 1
for i in range(1,No3+1):
    fact *= i
print("factorial =", fact)

'''
x = 1
while x<=10:
    print(x)
    x+=1

x = 0
while x<10:
    x+=1
    if x == 5:
        continue
    print(x)
    
'''
    

# Reverse Count
Num=int(input("Enter Your Number(For Factorial): "))
orgNum = Num
rev = 0                 
while Num > 0:
    digit = Num%10
    rev = rev*10 + digit    
    Num = Num//10

print("reverse: ", rev)

if orgNum == rev:
    print(orgNum," is a palindrome number.")
else:
    print(orgNum, "is not a palindrome number.")

# prime number----

uNum = int(input("Enter any number (check for prime number.): ")) 
is_prime = True

for i in range(2,uNum):   
    if uNum%i == 0:      
        is_prime = False
        break
    
if is_prime:
    print(uNum," is a prime number")
else:
    print(uNum, " is not a prime number.")


for n in range(2,100):
    is_primee = True
    for i in range(2,n):   
        if n%i == 0:      
            is_primee = False
            break
    if is_primee:
        print(n)
