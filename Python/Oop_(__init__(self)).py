# __init__ method
class school:
    def __init__(self,roll,name,marks):
        self.roll=roll
        self.name=name
        self.marks=marks
    def add(self):
        students[self.roll]={"Name":self.name,"Marks":self.marks}
        return students
    def rem(self):
        students.pop(self.roll)
        return students


p1=school("E101","John",21)
students={}
p1.add()
p2=school("E102","Cris",20)
p2.add()
p3=school("E103","Rao",32)
p3.add()
rem_p2=school("E102","Cris",20)
rem_p2.rem()

print(students)
