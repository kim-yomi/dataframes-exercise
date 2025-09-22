import pandas as pd

# Sample sales dataset (20 rows)
data = {
    "OrderID": range(1001, 1021),
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Monitor", "Laptop", 
        "Headphones", "Mouse", "Chair", "Desk", "Laptop",
        "Printer", "Keyboard", "Monitor", "Mouse", "Laptop",
        "Headphones", "Desk", "Monitor", "Printer", "Chair"
    ],
    "Category": [
        "Electronics", "Accessories", "Accessories", "Electronics", "Electronics",
        "Accessories", "Accessories", "Furniture", "Furniture", "Electronics",
        "Electronics", "Accessories", "Electronics", "Accessories", "Electronics",
        "Accessories", "Furniture", "Electronics", "Electronics", "Furniture"
    ],
    "Quantity": [2, 5, 3, 4, 1, 6, 10, 2, 1, 3, 2, 4, 2, 7, 5, 3, 2, 4, 1, 6],
    "Price": [800, 20, 50, 200, 850, 40, 25, 150, 300, 900, 120, 55, 250, 20, 750, 35, 280, 220, 110, 180],
    "Customer": [
        "Alice", "Bob", "Charlie", "Diana", "Ethan",
        "Fiona", "George", "Hannah", "Ian", "Jane",
        "Kyle", "Laura", "Mike", "Nina", "Oscar",
        "Paul", "Queen", "Robert", "Sarah", "Tom"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "West", "North", "South", "East", "West"
    ]
}
# Create DataFrame
df = pd.DataFrame(data)

#Exercise 1
df["Total"] = df["Quantity"] * df["Price"]
print(f"First five rows: {df.head(5)}")
print(f"Number of rows and columns: {df.shape}")
print(f"Column names: {df.columns}")

#Exercise 2
df["Discount"] = (df["Price"] * 0.1).where(df["Quantity"] >= 5, 0)

df["Final Total"] = df["Total"] - df["Discount"]

print(df[["OrderID", "Product", "Total", "Discount", "Final Total"]])

#Exercise 3
new_row = {
    "OrderID": 1021,
    "Product": "Tablet",
    "Category": "Electronics",
    "Quantity": 2,
    "Price": 450,
    "Customer": "Victor",
    "Region": "East"
}

df = df._append(new_row, ignore_index=True)
df["Total"] = df["Quantity"] * df["Price"]

print(f"Last 3 rows after adding new row: \n{df['Total'].tail(3)}")

#Exercise 4

#Show initial price of Mouse
print(f"Initial price of Mouse\n{df[df['Product'] == 'Mouse']}")

df.loc[df["Product"] == "Mouse", "Price"] = 30
df["Total"] = df["Quantity"] * df["Price"]

print(f"Updated price of Mouse\n{df[df['Product'] == 'Mouse']}")

#Exercise 5

print(f"Original columns: \n{df.head()}")
df = df.drop(columns=["Discount"])
df = df.drop(columns=["Final Total"])
print(f"Updated columns: \n{df.head()}")

#Exercise 6

print(f"Original shape: {df.shape}")
df = df.drop(df[df["OrderID"] == 1010].index, axis=0)
df = df.drop(index=0)
print(f"New shape: {df.shape}")

#Exercise 7

result1 = df[(df["Category"] == "Electronics") & (df["Quantity"] >= 3)]
print(f"Product is Electronics and Quantity >= 3: \n{result1}")

result2 = df[df["Price"] > 500]
print(f"Price is greater than 500: \n{result2}")

count_north = df[df["Region"] == "North"]
print(f"North orders: \n{count_north}")

#Exercise 8

west_sales = df[df["Region"] == "West"]
print(f"Sales in West Region: \n{west_sales}")

alice_sales = df[df["Customer"] == "Alice"]
print(f"Sales to Alice: \n{alice_sales}")

subset_sales = df[df["Product"].isin(["Laptop", "Printer"])]
print(f"Sales of Laptops and Printers: \n{subset_sales}")

#Exercise 9

print(f"Original prices for Furniture: \n{df[df['Category'] == 'Furniture']}")
df.loc[df["Category"] == "Furniture", "Price"] *= 1.10
df["Total"] = df["Quantity"] * df["Price"]
print(f"Updated prices for Furniture: \n{df[df['Category'] == 'Furniture']}")

#Exercise 10

sorted_df = df.sort_values(by="Total", ascending=True)
print(f"Sorted dataframe: \n{sorted_df.head()}")

print(f"Sort by top 5 sales: \n{sorted_df.tail(5)}")

multi_sort = df.sort_values(by=["Region", "Customer"])
print(f"Multi-level sort by Region and Customer: \n{multi_sort.head()}")