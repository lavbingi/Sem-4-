import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

#1
df=pd.read_csv("Student_Dataset.csv")
sns.boxplot(x='Department',y='GPA',data=df)
plt.title('GPA, disturubution by Department')
plt.show()
#2
sns.violinplot(x='Internship_Completed',y='Project_Score',data=df)
plt.title("Project Score by Intership completed")
plt.show()
#2

def categorize_performance(gpa):
    if gpa >= 8.5:
        return "Excellent"
    elif gpa >= 7.0:
        return "Good"
    elif gpa >= 5.0:
        return "Average"
    else:
        return "Poor"

# Apply function and create the column
df['Performance_Category'] = df['GPA'].apply(categorize_performance)

sns.countplot(x='Performance_Category',data=df)
plt.title("Count of student by perfromance category")
plt.show()

#4
corr_matrix=df[['GPA','Attendance (%)','Project_Score']].corr()
sns.heatmap(corr_matrix,annot=True,cmap='coolwarm')
plt.title("Correlation  Heatmap")
plt.show()

#5
sns.pairplot(df,vars=['GPA','Attendance (%)','Project_Score'],hue='Year')
plt.show()

