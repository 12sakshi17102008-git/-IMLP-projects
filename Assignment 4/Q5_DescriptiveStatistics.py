import pandas as pd
import numpy as np

# Sample dataset
data = {
    "Marks": [75, 80, 85, 90, 95, 70, 88]
}

df = pd.DataFrame(data)

# Descriptive Statistics
mean = df["Marks"].mean()
median = df["Marks"].median()
std_dev = df["Marks"].std()
variance = df["Marks"].var()
quartiles = df["Marks"].quantile([0.25, 0.50, 0.75])

print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)
print("Variance:", variance)

print("\nQuartiles:")
print(quartiles)
