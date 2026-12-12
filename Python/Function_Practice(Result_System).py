name=["hist",'math',"sci","eng","eco","geo"]
marks=[56,49,38,70,72,29]

def calculate_total(marks):
    return  sum(marks)
total=calculate_total(marks)
print(total)

def calculate_percentage(total):
    return total/len(marks)
percentage=calculate_percentage(total)
print(percentage)

def calculate_grade(percentage):
    if percentage>30:
        return("Grade = D")
    elif percentage>40:
        return("Grade = C")
    elif percentage>50:
        return("Grade = B")
    elif percentage>65:
        return("Grade = A")
    else:
        return("Grade = F")
        
grade=calculate_grade(percentage)
print(grade)

def display_result(name,marks):
    return (name[marks.index(max(marks))]),max(marks)
display=display_result(name,marks)
print(display)
