import pandas as pd

# df = pd.read_csv("customers-100.csv")

# #print(df) ##Prints a review of the data in the csv file.
# print(df.to_string()) ##Prints the entire data in the csv file.

##Printing and importing json files

df = pd.read_json("sample-array.json")

print(df.to_string()) 