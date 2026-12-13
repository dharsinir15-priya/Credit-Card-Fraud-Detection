
import pandas as pd

# Load original dataset
data = pd.read_csv("dataset/creditcard.csv")

print("BEFORE DATA CLEANING")
print("Total Rows:", data.shape[0])
print("Total Columns:", data.shape[1])
print("Duplicate Records:", data.duplicated().sum())
print("Missing Values:", data.isnull().sum().sum())

# Remove duplicate records
data = data.drop_duplicates()

print("\nAFTER DATA CLEANING")
print("Total Rows:", data.shape[0])
print("Total Columns:", data.shape[1])
print("Duplicate Records:", data.duplicated().sum())
print("Missing Values:", data.isnull().sum().sum())

# Count normal and fraudulent transactions
print("\nTRANSACTION DETAILS")
print(data["Class"].value_counts())

# Save cleaned dataset
data.to_csv("dataset/cleaned_creditcard.csv", index=False)

print("\nCleaned dataset saved successfully!")
