import pandas as pd

df=pd.read_csv("titanic.csv")
print("1.First 5 rows of the dataset:")
print(df.head())
print("\n"+"="*50+"\n")


filtered_df=df[df['Age']>30]
print("2.Passengers with age > 30:" )
print(filtered_df.head())
print("\n"+"="*50+"\n")

df_filled=df.copy()
df_filled['Age'].fillna(30,inplace=True)
print("3.Dataset after filling missing Age values with 30:")
print(df_filled.head())

#4.
df_cleaned=df.dropna()
print("4.Dataaet after drooping missing values:")
print(df_cleaned.head())