import pandas as pd

# 1. Read the Titanic dataset from a CSV file and display the first few rows
df = pd.read_csv("titanic.csv")
print("1. First 5 rows of the dataset:")
print(df.head())
print("\n" + "="*50 + "\n")

# 2. Filter passengers with age > 30
filtered_df = df[df['Age'] > 30]
print("2. Passengers with Age > 30:")
print(filtered_df.head())  # show only first few rows
print("\n" + "="*50 + "\n")

# 3. Replace missing age values with 30
df_filled = df.copy()
df_filled['Age'].fillna(30, inplace=True)
print("3. Dataset after filling missing Age values with 30:")
print(df_filled.head())
print("\n" + "="*50 + "\n")

# 4. Remove rows with any missing values
df_cleaned = df.dropna()
print("4. Dataset after dropping rows with missing values:")
print(df_cleaned.head())
print("\n" + "="*50 + "\n")

# 5. Maximum and minimum age
max_age = df['Age'].max()
min_age = df['Age'].min()
print("5. Max and Min Age:")
print("Maximum Age:", max_age)
print("Minimum Age:", min_age)
