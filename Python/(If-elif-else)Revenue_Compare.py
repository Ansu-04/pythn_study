Sale1=int(input("Enter Previous Year's Sale : "))
Sale2=int(input("Enter Current Year's Sale : "))
Comp=Sale2-Sale1

if Comp>0:
    Sales="Growth"
    Comment="Your Current Year's Sale Is Greater Than Your Previous Year's Sale By - ",Comp
elif Comp<0:
    Sales="Decline"
    Comment="Your Current Year's Sale Is Greater Than Your Previous Year's Sale By - ",Comp
else:
    Sales="No Change"
    Comment="Your Current Year's Sale Is Equal To Your Previous Year's Sale By - ",Comp
print(Comment,"(",Sales,")")


# Quantity
user=int(input("Enter Quantity : "))
if user==0:
    Quantity="Out of stock"
elif user<10:
    Quantity="Low Stock"
else:
    Quantity="In Stock"
print(Quantity)
