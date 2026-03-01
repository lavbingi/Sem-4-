
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("Student_Dataset.csv")

# 1️⃣ Average Project Score by Department
df.groupby('Department')['Project_Score'].mean().plot(kind='bar', title='Average Project Score by Department')
plt.xlabel('Department')
plt.ylabel('Average Project Score')
plt.show()

# 2️⃣ GPA trend for first 50 students
df.head(50).plot(x='Student_ID', y='GPA', kind='line', title='GPA Trend for First 50 Students')
plt.ylabel("GPA")
plt.show()

# 3️⃣ Proportion of students by Year
df['Year'].value_counts().plot(kind='pie', autopct='%1.1f%%', title='Proportion of Students by Year')
plt.ylabel("")
plt.show()

# 4️⃣ Histogram of Attendance (%)
df['Attendance (%)'].plot(kind='hist', bins=10, edgecolor='black', title='Histogram of Attendance (%)')
plt.xlabel("Attendance (%)")
plt.show()

# 5️⃣ GPA vs Project Score scatter plot
df.plot(kind='scatter', x='GPA', y='Project_Score', title='GPA vs Project Score')
plt.show()
