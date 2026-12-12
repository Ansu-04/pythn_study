# Student Scholorship And Result System

Attendance=int(input("Enter Your Attendance : "))
Marks=int(input("Enter Your Marks : "))
Family_Income=int(input("Enter Your Family Income : "))

if Attendance<50:
    Result = "Disqualfied"
    Scholorship = 0
else:
    if Marks<40:
        Result = "Fail"
        Scholorship = 0
    elif Marks>40 and Marks<59:
        Result = "Pass"
        Scholorship = 0
    elif Marks>60 and Marks<74:
        Result = "Second Class"
        Scholorship = 20000
    elif Marks>75 and Marks<89:
        Result = "First Class"
        Scholorship = 30000
    else:
        Result = "Distinction"
        Scholorship = 50000
        if Family_Income<200000:
            Scholorship=Scholorship+10000
        else:
            Scholorship=0

print(("Result ="),Result,",",("Scholorship ="),Scholorship)
