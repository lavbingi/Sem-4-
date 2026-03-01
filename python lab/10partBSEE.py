import pandas as pd

df=pd.read_csv('titanic.csv')

max_age=df['Age'].max()
min_age=df['Age'].min()
print("1.Maximum and minimum")
print("Maximum Age:",max_age)
print("Minimum Age:",min_age)
print("\n"+"="*50+"\n")

#2.
discount_df=pd.DataFrame({
    'PassengerId':[1,2,3,4,5],
    'Discount':[10,15,5,0,20]

})
merged_df=pd.merge(df,discount_df,on='PassengerId',how='left')
print("2.Merged DataFrame (with Discount):")
print(merged_df.head())
print("\n"+"="*50+"\n")

#3.
dupilcated_rows=df[df.duplicated()]
print(f"Number of duplicated rows:{dupilcated_rows.shape[0]}")
df_cleaned=df.drop_duplicates()
print("3.Cleaned DataFrame after removing duplicates:")
print(df_cleaned.head())  
print("\n"+"="*50+"\n")


#4.
df.to_excel('titanic_cleaned.xlsx',index=False)
print("\n 4.cleared dataset saved in titanic_cleaned.xlsx")