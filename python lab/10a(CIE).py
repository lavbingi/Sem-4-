# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

# Get an iterator using iter()
iterator = iter(numbers)

print("List elements using iter() and next():")

# Use a loop to manually get items using next()
while True:
    try:
        # Get the next item
        item = next(iterator)
        print(item)
    except StopIteration:
        # StopIteration means no more items
        print("No more items in the list.")
        break
