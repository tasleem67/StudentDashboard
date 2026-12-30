import pandas as pd
#create employee datasset
data = {
    "EmpID":[101, 102, 103, 104, 105],
    "EmpName":["Aman", "Mahir", "Tasleem", "Zaid", "Umair"],
    "Salary":[25000, 35000, 40000, 45000, 30000]
}
#Convert into DataFrame
df = pd.DataFrame(data)
# Display dataset
print(df)
# Save dataset into CSV file
df.to_csv( "emp1.csv", index=False)
print("Dataset created successfully")
# add new Record with missing values
# Read existing employee dataset
df = pd.read_csv("emp1.csv")
#Add a new employee record with missing salary
new_record = {
    "EmpID": 106,
    "EmpName": "Anu",
    "Salary": None  #None represent a missing value in python
}
# Add  new record to DataFrame
df.loc[len(df.index)] = new_record
#Save update dataset
df.to_csv("emp1.csv", index=False)
# Display update dataset
print(df)
print("New employee record created successfully")

#Fill the missing value using fillna()
# Read existing employee dataset
df = pd.read_csv("emp1.csv")
#Fill missing salary with 30000
df["Salary"] = df["Salary"].fillna(30000)
df.to_csv("emp1.csv", index=False)
print("\After filling missing values:")
print(df)
print("\nMissing values filled successfully")