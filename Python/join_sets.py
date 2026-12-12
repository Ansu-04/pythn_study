# join sets
alp={"a","b","c"}
num={5,9,2}
color={"red","blue","orange"}
fruits={"apple","orange","mango"}
#update
#union ( | )
unionset=alp.union(num,color,fruits) #merge sets into new variable
Uniset=alp|num|color|fruits
print(unionset)
print(Uniset)
#intersection ( & )
same=color.intersection(fruits) #find common element from both sets
Same=fruits&color
print(same)
print(Same)
#difference ( - )
diff=color.difference(fruits) # return the element of 1st set (exclude the element present in 2nd set) 
Diff=fruits-color
print(diff)
print(Diff)
#symmetric_difference ( ^ )
odd=color.symmetric_difference(fruits) # return the uncommon element
Odd=color^fruits
print(odd)
print(Odd)
#update (update function merge,remove common $ uncommon and find difference
#        without creating a new variable)
color={"red","blue","orange"}
fruits={"apple","orange","mango"}
color.intersection_update(fruits)
print("common =",color)
color={"red","blue","orange"}
fruits={"apple","orange","mango"}
color.difference_update(fruits)
print("Difference =",color)
color={"red","blue","orange"}
fruits={"apple","orange","mango"}
color.symmetric_difference_update(fruits)
print("Uncommon =",color)
