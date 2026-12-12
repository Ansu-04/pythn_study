tup1=("red","green","blue")
tup2=("apple","banana","cherry")
y=list(mytuple)
y.append("BROWN")
mytuple=tuple(y)
print(mytuple)
print()
#unpacking tupple
(a,b,c,d)=mytuple
# loop
for x in mytuple:
    print(x)
print()
#using f-string
print(f"Using F-string\n{a}\n{b}\n{c}\n{d}")
print()
