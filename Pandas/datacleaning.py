import pandas as pd

#Data cleaning - removing or fixing incorrect, corrupted, incorrectly formatted, duplicate, or incomplete data within a dataset

df = pd.read_csv("student_records.csv")

# print(df.info())
df = df.drop(columns = ["name", "height"])

# print(df)

#Handle missing data - drop rows with missing values

df = df.dropna(subset=["weight"])

df = df.fillna({"weight":"None"})


#Fix inconsistent values

df["gender"] = df["gender"].replace({"Non-binary":"Male"})


#Stasndardize text

df["name"] = df["name"].str.lower()

#Fix data types
df["age"] = df["age"].astype("int64")

#Duplicate values

df = df.drop_duplicates()
print(df)