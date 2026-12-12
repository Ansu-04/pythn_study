#LIST QUESTIONS
No=int(input("Enter Number :"))
List1=[]
List2=[]
while No!="q":
    List1.append(int(No))
    List2.append(int(No))
    print("Number Added")
    No=input("(q to exit) Enter Number :")
print(List1)
List3=List2

#Sum Of Element
print(f"Sum Of All Element In List Is {sum(List1)}")

#Max Of Element
print(f"Maximum Element In List Is {max(List1)}")

#Even
Even=[]
Odd=[]
for e in List1:
    if e%2==0:
        Even.append(int(e))
    else:
        Odd.append(e)
Oddcount=len(Odd)
print(f"Even Numbers In List Is {Even}")
print(f"Odd Count In The List Is {Oddcount}")

#Reverse
List2.sort(reverse=True)
print(List2)
#Find Duplicate
#Remove Duplicate
#count Frequency
# Pallindrome Check
if List1==List2:
    print("Your List Is A Pallindrome")
else:
    print("Your List Is Not Pallindrome")
#Common Element In Two List
#Rotate list Left
    
List3 = [23,4,55,5]
rotate = List3[1:]+List3[:1]
print(rotate)
#Prime Numbers
#Convert to String
ListStr=["Python","is", "easy"]
print(" ".join(ListStr))
#Average
print(sum(List1)/len(List1))
#remove zero
noZero=[23,0,1,-4,435,0]
remZero = []
for i in noZero:
    if i != 0:
        remZero.append(i)
print(remZero)
#Multiply All Element

