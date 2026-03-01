import numpy as np
import pandas as pd

df = pd.read_csv("Student_Dataset.csv")

# 1️⃣ Print missing values per column
print("Printing the missing values per column")
print(df.isnull().sum())

# 2️⃣ Drop duplicates and reset index
df = df.drop_duplicates().reset_index(drop=True)

# 3️⃣ Find rows where GPA < 0 or GPA > 10
outliers = df[(df['GPA'] < 0) | (df['GPA'] > 10)]
print("\nOutlier GPA rows:\n", outliers)

# Replace outliers with NaN
df.loc[(df['GPA'] < 0) | (df['GPA'] > 10), 'GPA'] = np.nan
print(df.loc[(df['GPA'] < 0) | (df['GPA'] > 10), ['Student_ID', 'GPA']])


# Fill NaN in GPA with mean of valid GPA values
df['GPA'] = df['GPA'].fillna(df['GPA'].mean())

# 4️⃣ Convert columns to appropriate data types
df['Department'] = df['Department'].astype('category')
df['Internship_Completed'] = df['Internship_Completed'].astype('category')
df['Year'] = df['Year'].astype('category')
