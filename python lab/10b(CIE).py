import re

# Sample block of text
text = """
You can reach out to our support at (123) 456-7890 or call the office directly at 987-654-3210.
Emergency numbers include: (555) 123-4567, 321-654-0987.
"""

# Regular expression pattern for phone numbers
pattern = r'\(?\d{3}\)?[- ]?\d{3}-\d{4}'

# Find all phone numbers in the text
phone_numbers = re.findall(pattern, text)

# Display results
print("Phone numbers found in the text:")
for number in phone_numbers:
    print(number)
