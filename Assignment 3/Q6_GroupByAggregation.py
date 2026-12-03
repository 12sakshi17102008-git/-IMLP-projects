import pandas as pd

# Create Employee DataFrame
data = {
    "Employee": ["Aman", "Sakshi", "Rahul", "Priya", "Neha"],
    "Department": ["IT", "HR", "IT", "HR", "IT"],
    "Salary": [50000, 45000, 55000, 40000, 60000]
}

df = pd.DataFrame(data)

print("Employee Data:")
print(df)

# Group by Department
grouped = df.groupby("Department")

print("\nMean Salary by Department:")
print(grouped["Salary"].mean())

print("\nTotal Salary by Department:")
print(grouped["Salary"].sum())

print("\nEmployee Count by Department:")
print(grouped["Salary"].count())
