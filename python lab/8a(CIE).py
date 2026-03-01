import pandas as pd

# Load the dataset
df = pd.read_csv("chipotle.csv")

# Convert item_price from string to float
df['item_price'] = df['item_price'].replace('[\$,]', '', regex=True).astype(float)

# 1. Number of unique orders
unique_orders = df['order_id'].nunique()
print("1. Number of unique orders:", unique_orders)

# 2. Average revenue per order
order_totals = df.groupby('order_id')['item_price'].sum()
average_revenue = order_totals.mean()
print("2. Average revenue per order: $", round(average_revenue, 2))

# 3. Number of different items sold
unique_items = df['item_name'].nunique()
print("3. Number of unique items sold:", unique_items)

# a. Top 5 items by total quantity sold
top_items = df.groupby('item_name')['quantity'].sum().sort_values(ascending=False).head(5)
print("3a. Top 5 items by quantity sold:\n", top_items)

# 4. Unique values in `choice_description`
unique_choice_descriptions = df['choice_description'].nunique()
print("4. Number of unique choice descriptions:", unique_choice_descriptions)

# 5. Order with the highest total bill amount
order_total = df.groupby('order_id')['item_price'].sum()
highest_order_id = order_total.idxmax()
highest_order_amount = order_total.max()
print(f"5. Order ID with the highest bill: {highest_order_id} (${round(highest_order_amount, 2)})")

# 6. Items with inconsistent pricing
inconsistent_prices = df.groupby('item_name')['item_price'].nunique()
inconsistent_items = inconsistent_prices[inconsistent_prices > 1]
print("6. Items with inconsistent pricing:\n", inconsistent_items)



# 8. Average price of an item (per unit)
df['total_price'] = df['item_price'] / df['quantity']
avg_item_price = df['total_price'].mean()
print("8. Average price per item (unit): $", round(avg_item_price, 2))

# 9. List all unique item prices and their items
unique_prices = df.groupby('item_price')['item_name'].unique()
print("9. Unique item prices and associated items:\n", unique_prices)

# 10. Display all orders that included "Canned Soda"
canned_soda_orders = df[df['item_name'].str.contains("Canned Soda", case=False, na=False)]
print("10. Orders including 'Canned Soda':\n", canned_soda_orders)
