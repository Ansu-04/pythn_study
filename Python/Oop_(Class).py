#Class
class school:
    class students:
        class Div_A:
            class A1:
                name = "Bhavesh"
                age = 21
            class A2:
                name = "Niraj"
                age = 20
        class Div_B:
            class B1:
                name = "Raj"
                age = 21
            class B2:
                name = "Parv"
                age = 22
    class Teachers:
        class hin:
            name = "saroj"
            exp = 10
        class eng:
            name = "praveen"
            exp = 18
sch=school()
stu=sch.students()
divA=stu.Div_A()
a1=divA.A1()
a2=divA.A2()
divB=stu.Div_B()
b1=divB.B1()
b2=divB.B2()
tea=sch.Teachers()
hin=tea.hin()
eng=tea.eng()
print(sch.students.Div_A.A1.name)
print(a1.age,"\n")
print(hin.name,"\n",hin.exp)
