import pandas as pd

# Load the dataset
df = pd.read_csv('EmployeeID_dataset.csv')

# Show column names so you can verify
print("Columns in the dataset:", df.columns.tolist())

# 1️⃣ Rank employees based on their salary within their department
# Assuming columns are 'Department' and 'Salary'
df["SalaryRank"] = df.groupby("Department")["Salary"].rank(ascending=False)
print("\n1️⃣ Salary rank within each department:")
print(df[["EmployeeID", "Department", "Salary", "SalaryRank"]].head())

# 2️⃣ Which JoiningYear has the most employees still in the company?
# Assuming columns are 'JoiningYear' and 'CurrentlyEmployed'
most_employed_year = df[df["LeftCompany"] == True]["JoiningYear"].value_counts().idxmax()
print("\n2️⃣ Joining year with most employees still in company:", most_employed_year)

# 3️⃣ Employees over 50 and still working
# Assuming columns 'Age' and 'CurrentlyEmployed'
over_50 = df[(df["Age"] > 50) & (df["LeftCompany"] == True)]
print("\n3️⃣ Employees over 50 and still working:")
print(over_50[["EmployeeID", "Age", "LeftCompany"]].head())

# 4️⃣ Compute average projected salary with 5% annual growth since joining
# Assuming column 'JoiningYear' exists
df["YearsWorked"] = 2025 - df["JoiningYear"]
df["ProjectedSalary"] = df["Salary"] * (1.05 ** df["YearsWorked"])
trend = df.groupby("YearsWorked")["ProjectedSalary"].mean()
print("\n4️⃣ Average projected salary by years worked:")
print(trend)

# 5️⃣ Create age bins and compute average salary for each bin
age_bins = pd.cut(df["Age"], bins=[20, 30, 40, 50, 60, 70])
avg_salary_by_age = df.groupby(age_bins, observed=False)["Salary"].mean()
print("\n5️⃣ Average salary by age bin:")
print(avg_salary_by_age)
