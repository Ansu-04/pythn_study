import pandas as pd


data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015],
    "Customer": ["Rahul", "Priya", "Amit", "Sneha", "Arjun",
                 "Neha", "Vikram", "Anjali", "Rohan", "Pooja",
                 "Karan", "Meera", "Aditya", "Simran", "Nikhil"],
    "City": ["Mumbai", "Delhi", "Pune", "Mumbai", "Bangalore",
             "Delhi", "Pune", "Chennai", "Mumbai", "Bangalore",
             "Delhi", "Pune", "Chennai", "Mumbai", "Delhi"],
    "Product": ["Laptop", "Phone", "Headphones", "Laptop", "Tablet",
                "Phone", "Laptop", "Smartwatch", "Phone", "Tablet",
                "Headphones", "Laptop", "Phone", "Smartwatch", "Laptop"],
    "Category": ["Electronics", "Electronics", "Accessories", "Electronics", "Electronics",
                 "Electronics", "Electronics", "Accessories", "Electronics", "Electronics",
                 "Accessories", "Electronics", "Electronics", "Accessories", "Electronics"],
    "Quantity": [1, 2, 3, 1, 2, 1, 1, 2, 3, 1, 4, 1, 2, 2, 1],
    "Price": [60000, 25000, 2000, 55000, 30000, 22000, 65000, 8000,
              24000, 28000, 1500, 62000, 23000, 9000, 58000],
    "Discount": [5, 10, 0, 15, 5, 10, 0, 5, 10, 0, 0, 15, 5, 10, 5],
    "Rating": [4.5, 4.2, 4.0, 4.8, 4.1, 3.9, 4.7, 4.3, 4.0, 4.4,
               3.8, 4.9, 4.2, 4.1, 4.6]
}

#Find all products where Price > 30000.
df = pd.DataFrame(data)
a = df["Price"] > 30000
print(df[a].to_string(),"\n")

#Find all customers from Mumbai.
b = df["City"] == "Mumbai"
print(df[b].to_string())

#Find the maximum and minimum Price.
#Find orders where Quantity >= 2.
#Sort the data by Price from highest to lowest.
#Find the average rating.
#Find the total quantity sold.
#Calculate Revenue = Quantity × Price.
#Find the total revenue.
#Find the average price for each Category.
#Find total sales for each City.
#Find the most expensive product.
#Find customers who received a discount of 10% or more.
#Count how many times each product was ordered.
#Find the city with the highest total revenue.
