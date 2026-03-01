import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("EmployeeID_dataset.csv")
print("Columns in the dataset:", df.columns.tolist())

# 1️⃣ Pivot table: total employees by JoiningYear and Department
pivot = pd.pivot_table(df, index="JoiningYear", columns="Department", values="EmployeeID", aggfunc="count", fill_value=0)
print("\nEmployee count pivot table:\n", pivot)

# 2️⃣ Which department has more remote workers?
remote_counts = df[df["RemoteWork"] == True]["Department"].value_counts()
print("\nRemote workers per department:\n", remote_counts)

# 3️⃣ Salary standard deviation by department
salary_std = df.groupby("Department")["Salary"].std()
print("\nSalary standard deviation by department:\n", salary_std)

# 4️⃣ Histogram of Performance Score for male employees
male_perf = df[df["Gender"] == "Male"]
plt.hist(male_perf["PerformanceScore"], bins=10, edgecolor="black")
plt.title("Performance Score (Male Employees)")
plt.xlabel("Performance Score")
plt.ylabel("Count")
plt.grid(True)
plt.show()

# 5️⃣ Work hours vs chance of leaving
# Create LeftCompany column
df["LeftCompany"] = df["LeftCompany"].astype(int)  # Already present in your dataset
corr = df["WorkHoursPerWeek"].corr(df["LeftCompany"])
print("\nCorrelation between Work Hours and Leaving:", corr)
# 6️⃣ Top 5 highest earning employees per department
top5 = df.sort_values(by=["Department", "Salary"], ascending=[True, False]).groupby("Department").head(5)
print("\nTop 5 highest earners per department:\n", top5[["EmployeeID", "Salary"]])
