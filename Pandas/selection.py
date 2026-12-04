import pandas as pd

df = pd.read_csv("customers-100.csv", index_col = "First Name")


#SELECTION BY COLUMN
#print(df["Company"].to_string())
#print(df["First Name"].to_string())
#print(df["Customer Id"].to_string())
#print(df[["First Name", "Last Name"]].to_string())  #Selecting multiple columns

#SELECTION BY ROW

#print(df.loc["Grace",["Last Name", "Company", "Email"]])  #Selecting a row by index label
#Range
# print(df.loc["Marcus":"Grace",["Last Name", "Company", "Email"]])  #Selecting a range of rows by index label

# #By Inices
# print(df.iloc[0:20:2, 0:2])

name = input("Enter a name: ")

try:
    print(df.loc[name])

except KeyError:
    print(f"{name} not found.")