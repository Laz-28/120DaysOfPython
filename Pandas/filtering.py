#Filtering - keeping rows based on a condition
import pandas as pd
df = pd.read_csv("customers-100.csv")


#latest = df[df["Index"] > 90]
late_names = df[df["First Name"] > "T"]

#johns = df[df["First Name"] == "Faith"]
#print(latest)

#print(late_names.to_string())
#print(johns.to_string())

# specific_names = df[(df["First Name"] == "Faith") | (df["First Name"] == "Peter") ]
# print(specific_names.to_string())

#And operator in pandas  = &
# specific_names = df[(df["First Name"] == "Faith") & (df["Last Name"] == "Muriuki") ]
# print(specific_names.to_string())

