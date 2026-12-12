# Practice

# Fibonacci series
Num=int(input("Enter the number : "))
t1=0
t2=1
t3=t1+t2
print(t1)
print(t2)
while t3<Num:
    print(t3)
    t1=t2
    t2=t3
    t3=t1+t2


num=int(input("Enter the number for find fibonacci series: "))
a,b = 0,1
for i in range(num):
    print(a)
    a,b = b,a+b

# Number Guess

secret = 7
guess = 0

while guess != secret:
    guess = int(input("Enter a number: "))
    if guess> secret:
        print("to high")
    elif guess<secret:
        print("to low")
        
print("correct")

# Smallest And Largest Number Using loop
listnum = [11,43,56,56,32,9]
smallest = listnum[0]
highest = listnum[0]

for n in listnum:
    if n < smallest:
        smallest = n
    elif n > highest:
        highest = n

print("smallest value: ", smallest)
print("highest value: ", highest)
