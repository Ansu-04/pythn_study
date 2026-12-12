#Remove and Replace
#1
List=["Apple","Banana","Cherry","Guava","Mango"]
List.remove("Guava")#Required Str
print(List)
#2
List=["Apple","Banana","Cherry","Guava","Mango"]
List.clear()#clear All element
print(List)
#3
List=["Apple","Banana","Cherry","Guava","Mango"]
List.pop(2)#Index  No. is Used
print(List)

#Add
#4
List=["Apple","Banana","Cherry","Guava","Mango"]
List.append("Orange")#add at the end
print(List)
#5
List=["Apple","Banana","Cherry","Guava","Mango"]
List.insert(2,"Orange")#add to a Specified Position Using Index No./syntex(Index no.,Element)
print(List)
#6
List=["Apple","Banana","Cherry","Guava","Mango"]
List.extend(List)#add List in a List
print(List)

#Find
#7
List=["Apple","Banana","Cherry","Guava","Mango"]
x=List.index("Guava")#returns Index No.

print(x)
#8
List=["Apple","Banana","Cherry","Guava","Mango"]
x=List.count("Apple")#Count the element in List
print(x)

# sorting
#9
List=["Apple","Banana","Cherry","Guava","Mango"]
List.reverse()#reverse Sort 
print(List)
#10
List=["Apple","Banana","Cherry","Guava","Mango"]
List.sort(reverse=False)#sort on Criteria
print(List)

#Copy
#11
List=["Apple","Banana","Cherry","Guava","Mango"]
a=List.copy()
print(a)
