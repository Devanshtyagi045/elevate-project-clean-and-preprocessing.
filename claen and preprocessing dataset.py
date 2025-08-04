import pandas as pd
import os
print(os.getcwd())

# Load your dataset
df = pd.read_csv("C:\\Users\\Devansh Tyagi\\Downloads\\Mall_Customers.csv")




# --- 1. Handle Missing Values ---
# View missing values
print(df.isnull().sum())

# Drop rows or fill missing values
df = df.dropna()  # or use df.fillna(value) for imputation

# --- 2. Remove Duplicates ---
df = df.drop_duplicates()

# --- 3. Standardize Text Columns ---
# Example: Clean gender column
df['Gender'] = df['Gender'].str.strip().str.lower()

# --- 4. Convert Dates to Consistent Format ---
# Example: Convert 'Date' column to datetime format
#df['Date'] = pd.to_datetime(df['Date'], errors='coerce')  # adjust column name accordingly

# --- 5. Rename Columns (clean & uniform) ---
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# --- 6. Fix Data Types ---
# Example: Convert age to integer
df['age'] = pd.to_numeric(df['age'], errors='coerce').astype('Int64')

# --- Summary of Changes ---
summary = {
    "Rows after dropping NAs and duplicates": len(df),
    "Columns renamed": list(df.columns),
    "Data types": df.dtypes.to_dict()
}
print(summary)

# --- Save cleaned dataset ---
df.to_csv("cleaned_dataset.csv", index=False)
# Strip and lower all column names to make them safe to access
df.columns = df.columns.str.strip().str.lower()

# Now check what columns you have
print(df.columns)
