'''
Name=input("Enter your name : ")
Log=input("Enter your log in time : ")
mydict={}
Members=0
while Name!="q":

    Members+=1
    mydict[f"Member {Members}"]={
        "Name": Name,
        "Log In Time": Log
    }
    Name=input("Enter your name : ")
    Log=input("Enter your log in time : ")
for x,obj in mydict.items():
    print(x)
    for y in obj:
        print(y,"=",obj[y])
'''
Students={"Roll_1":{"Name":"Ankit","Age":21,"Grade":"A"}}
print(type(Students))
