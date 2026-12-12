mysets={"apple","mango","guava","strawberry"}
sets={3,5,1,7,5,0,8,6}
print("mysets =",mysets)
print("sets =",sets)
mysets2=mysets
sets2=sets
print("mysets2 =",mysets2)
print("sets2 =",sets2)
# add
mysets.add("ORANGE")
print("add method used (orange):",mysets)

tropic={"BlueBerry"}
mysets.update(tropic)
print("update method used ",mysets)
#remove
mysets.remove("strawberry") # when not in A list Shows 'ERROR'
print("remove method used ",mysets)
mysets.discard("apple")#when not in a list skips
print("discard method used ",mysets)
mysets.pop() # remove the last item after print
print(mysets)
#del sets#-  #delete the entire set (it lead to raise an error
            #cause the set no longer exist)
print(sets)
sets.clear() # used to clear the entire items in the set 
print(sets)
# loop
for x in mysets2:
    print(x)
