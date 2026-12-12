global student
students={"E101":{"Name":"Ankit","Marks":60},
          "E102":{"Name":"Raj","Marks":55},
          "E103":{"Name":"Niraj","Marks":75},
          "E104":{"Name":"Ansh","Marks":90}}
#Add Data
def add_student(ID):
    name=input("Enter the Name :")
    marks=int(input("Enter Marks :"))
    students[ID]={"Name":name,"Marks":marks}

#View Data
def view_data(students):
    for roll,info in students.items():
        print(f'''
--------------
|    {roll}    |
--------------''')
        for x in info:
            print(f"""{x} = {info[x]}""")


#Search Data
def search_student(*find):
    for x,y in students.items():
        if x in find:
            print(f"Student Id :{x}\n {y}")
        
    for l,m in students.items():
        for n in m:
            if m[n] in find:
                print(f"{l}\n{m}")

#Update student
def update_student(*upd):
    for x in upd:
        name=input(f"Enter Name for change in {x} :")
        marks=int(input(f"Enter Age For Change in {x} :"))
        students[x]={"Name":name,"Marks":marks}


#Delete Student
def delete_student(*delete):
    for x in delete:
        del students[x]

#Calculate Average Marks
def average_marks(students):
    M=0
    for x,y in students.items():
        M+=students[x]["Marks"]
        print(M)
    print(M/len(students))
#average_marks(students)
#menu
print('''  :Queries:
Add Student
Remove Student
Update Student
Search Student
View Student
EXIT
  ''')
while True:
    user = input("Enter Your Query :")
    query = user.lower()
    match query:
        case "add":
            add = input("Enter New Id :")
            add_student(f"{add}")
        case "remove":
            rem = input("Enter Student Id You Want To Remove :")
            delete_student(f"{rem}")
        case "update":
            upd = input("Enter Student Id You Want To Update :")
            update_student(f"{upd}")
        case "search":
            src = input("Enter Student Id You Want To Search :")
            search_student(f"{src}")
        case "view":
            view_data(students)
        case "exit":
            print("Thank You")
            break
