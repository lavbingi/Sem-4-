import csv
with open("data.csv",'r') as file:
  readtext=csv.reader(file)
  for row in readtext:
      print(row)
