from numpy import random as r
import numpy as np
column = ["Order Id","Product Id","Quantity","Price","Discount (%)","Rating"]
data = np.array([
    [101,1,2,500,10,4.5],
    [102,2,1,1200,5,4.8],
    [103,3,5,200,15,4.2],
    [104,4,3,800,20,3.9],
    [105,5,4,150,0,4.7],
    [106,2,2,1200,10,4.1],
    [107,1,1,200,5,3.8],
    [108,6,6,500,25,4.9],
    [109,4,2,800,15,4.0],
    [110,3,3,150,0,4.6]
])
O_Id = data[:,0]
P_Id = data[:,1]
Qty = data[:,2]
Price = data[:,3]
Dis = data[:,4]
R = data[:,5]

#Total Number Of order In data set
print(f"1. Total Number Of Orders : {len(O_Id)}\n")

#Total Quantity Sold
print(f"2. Total Quantity Sold : {sum(Qty)}\n")

#Average Of Product Price
print(f"3. Average Of Product Price : {sum(Price)/len(Price)}\n")

#Find Maximum Rating
print(f"4. Maximum Rating : {max(R)}\n")

#Minimum Rating
print(f"5. Minimun Rating : {min(data[:,5])}\n")

#Display All Order Where Quantity Is Greater Than 2
order_id = O_Id
qty = Qty > 2
print(f"6. Order Id Where Order Quantity Is Greater Than 2 : {order_id[qty]}\n")

#Display All Order Where Discount Is Greater Than 10%
dis = Dis > 10
print(f"7. Order Id Where Order Discount Is Greater Than 10% : {order_id[dis]}\n")

#Display All Order Where Rating Is 4.5 or Higher
rating = data[:,5] >= 4.5
print(f"8. Order Id Where Rating is 4.5 Or Higher : {order_id[rating]}\n")

#Display All Order For Product Id = 3
prod = P_Id == 3
print(f"9. Order Id for product Id 3 : {order_id[prod]}\n")

#Find Number Of Unique Product Id
Uni_Prod_Id = []
No = 0
for x in P_Id:
    if x not in Uni_Prod_Id:
        Uni_Prod_Id.append(x)
        No += 1
print(f"10. No Of Unique Product Id : {No}\n")

#calculate the revenue of each order
rev = Qty * Price
print(f"11. Revenue of Each Order is : \n{rev}\n")

#total revenue before discount
print(f"12. Total Revenue Before Discount is : {sum(rev)}\n")

#Total Revenue After Applying Discount
print(f"13. Total Net Revenue After Applying Discout is : {sum(rev)-sum(Price/100*Dis)}\n")

#find average rating
Avg_R = sum(R)/len(R)
print(f"14. Average Rating : {Avg_R}\n")

#Display Proudct With Rating above Avg Rating
Rat =  R > Avg_R
print(f"15. Products With Rating Above {Avg_R} is : {order_id[Rat]}\n")

#Sort The DataBase By Price In ascending order
da = np.argsort(Price)
sortDa = data[da].astype('i')
print(f"16. DataBase According to Price :\n{sortDa}\n")

#sort The DataBase By Rating In Descending Order
dat = np.argsort(R)[::-1]
sortDat = data[dat].astype('i')
print(f"17. DataBase According to Rating(Descending) :\n{sortDat}\n")

#Find The Order With The Highest Quantity Sold
high = O_Id[np.where(Qty == max(Qty))]
print(f"18. Order With Highest Quantity Sold : {high}\n")

#Find The Order With The Lowest Price
low = O_Id[np.where(Price == min(Price))]
print(f"19. Order With Lowest Price : {low}\n")

#Display top 3 Order With The Highest Revenue
rev_high = np.argsort(rev)[-3:][::-1]
ss = np.searchsorted(rev,rev_high)
print(f"20. Top Three Orders With Highest Revenue is :")
for i in rev_high:
    print("     Order ID:", int(data[i, 0]), 
          "Revenue:", rev[i])
