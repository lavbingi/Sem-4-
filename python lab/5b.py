import csv

data=[
    {"Name":"Alice","Age":20},
    {"Name":"Bob","Age":24}
]
with open("output.csv",'w') as file:
 writer=csv.DictWriter(file,["Name","Age"])
 writer.writeheader()
 writer.writerows(data)