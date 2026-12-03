import pandas as pd

# Load CSV dataset
df = pd.read_csv("data.csv")

# Display first five rows
print("First 5 Rows:")
print(df.head())

# Add a new calculated column
df["Total"] = df["Marks"] + 10

# Drop columns with missing values
df = df.dropna(axis=1)

print("\nUpdated Dataset:")
print(df)
