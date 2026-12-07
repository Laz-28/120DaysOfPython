import pandas as pd
#aggregate functions = Reduce a set of values into a single summary value
#                      Used to summarize and analyze data
#                      Often used with the groupby() function

df = pd.read_csv("customers-100.csv")
df = pd.read_csv("student_records.csv")

#Whole dataframe
print(df.mean(numeric_only = True))
print(df.sum(numeric_only = True))
print(df.min(numeric_only = True))
print(df.max(numeric_only = True))
print(df.count(numeric_only = True))

#Single column
print(df["height"].mean())
print(df["weight"].sum())
print(df["height"].min())
print(df["weight"].max())
print(df["weight"].count())

#Groupby() function - used to group data based on a specific column and perform aggregate functions on each group

group = df.groupby("gender")

print(group["height"].mean())

print(group["height"].sum())

print(group["height"].min())    
print(group["height"].max())