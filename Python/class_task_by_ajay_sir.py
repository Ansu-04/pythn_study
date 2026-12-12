from math import pi,sqrt
# OOPs Question

class shape:
    
    def circle(self):
        r=int(input("Enter Radius To Find Area Of Circle :"))
        area_circle = pi*r*r
        return area_circle
    
    def rectangle(self):
        l=int(input("Enter Length For Area Of Rectangle :"))
        w=int(input("Enter Width For Area Of Rectangle :"))
        area_rectangle = l*w
        return area_rectangle
    
    def square(self):
        s = int(input("Enter Side For Area Of Square :"))
        area_square = s*s
        return area_square
    
    def triangle(self):
        b=int(input("Enter Base For Area Of Triangle :"))
        h=int(input("Enter Height For Area Of Triangle :"))
        area_triangle = 0.5*b*h
        return area_triangle

area=shape()
print("1: circle \n2: rectangle\n3: Square\n4: Triangle \n5: Exit")

while True:
    user = int(input("Enter choice :"))
    match user:
        case 1:
            print(area.circle())
        case 2:
            print(area.rectangle())
        case 3:
            print(area.square())
        case 4:
            print(area.triangle())
        case 5:
            print("Thank you.")
            break
        case _:
            print("Invalid choice")

