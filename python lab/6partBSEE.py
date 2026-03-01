import numpy as np
import pandas as pd
df=pd.read_csv("Student_Dataset.csv" )
# 1 Convert columns to appropriate data types
df['Department'] = df['Department'].astype('category')
df['Internship_Completed'] = df['Internship_Completed'].astype('category')
df['Year'] = df['Year'].astype('category')
print("\nColumn data types after conversion:")
print(df.dtypes)

#2
def categorize_performance(gpa):
    if gpa>=8.5:
      return "Excellent"
    elif gpa>=7.0:
       return "Good"
    elif gpa>=5.0:
       return "Average"
    else:
       return 'Poor'
df['Performance_Category']=df['GPA'].apply(categorize_performance)
print("\nSample of Performance_Category:")
print(df[['Student_ID', 'GPA', 'Performance_Category']].head())

#3 
print("\n average GPA and project Score for each department")
print(df.groupby("Department",observed=False)[['GPA','Project_Score']].mean())

#4
print("/n COunt by Internship Completion")
print(df['Internship_Completed'].value_counts())
print("\n Count by Years")
print(df['Year'].value_counts())