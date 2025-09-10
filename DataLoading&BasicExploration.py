# Import libraries
import pandas as pd

# Load the dataset
df = pd.read_csv("metadata.csv")

# Inspect first few rows
print(df.head())

# Data structure
print(f"Shape of dataset: {df.shape}")
print(df.info())

# Check for missing values
print(df.isnull().sum())

# Basic statistics for numerical columns (if any)
print(df.describe())
