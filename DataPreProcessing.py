import pandas as pd
import numpy as np



file_path = "C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Bronze/Stock.csv"
df = pd.read_csv(file_path)

print("Initial Shape:", df.shape)
print(df.info())


# Removing duplicate rows
df.drop_duplicates(inplace=True)

# Strip whitespace from column names
df.columns = df.columns.str.strip()

# Replace empty strings with NaN
df.replace(r'^\s*$', np.nan, regex=True, inplace=True)

print("After basic cleaning:", df.shape)


# saing the cleaned document
df.to_csv('C:/Users/deshin123/OneDrive/Documents/Data Projects/DataProcessor/Silver/Stock.csv', index=False)
print('File saved as csv')
