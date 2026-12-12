import numpy as np
student = ["Raj","Ankit","Niraj","Om"]
subject = ["Hin","Eng","Mar"]
marks = np.array([
    [78,85,90],
    [65,72,80],
    [88,91,95],
    [55,60,70]
])
#average marks of each student
print()
stu = -1
for x in marks:
    stu += 1
    print(f"Average Marks Scored by {student[stu]} : {sum(x)/len(x):.2f}")
#average marks of each subject
avg = np.stack((marks),axis=1)
print()
sub = -1
for x in avg:
    sub += 1
    print(f"Average Marks In {subject[sub]} : {sum(x)/len(x)}")
#highest marks
print()
highest_marks = []
for x in marks:
    highest_marks.append(max(x))
print(f"Highest Marks : {max(highest_marks)}")
#student with the highest total
print()
high = 0
Stu = 0
for x in marks:
    if sum(x) > high:
        high = sum(x)
        Stu += 1
        
print(f"Student With Highest Total : {high}")
