import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("bank-full.csv", sep=';')

# Display first 5 rows
print("\nFirst 5 Rows:\n")
print(df.head())

# Dataset Information
print("\nDataset Info:\n")
print(df.info())

# Check Missing Values
print("\nMissing Values:\n")
print(df.isnull().sum())

# Total users
total_users = len(df)

# Converted customers
customers = len(df[df['y'] == 'yes'])

# Conversion rate
conversion_rate = (customers / total_users) * 100

print("\nTotal Users:", total_users)
print("Converted Customers:", customers)
print("Conversion Rate: {:.2f}%".format(conversion_rate))

# Bar Chart
df['y'].value_counts().plot(kind='bar')

plt.title("Customer Conversion Analysis")
plt.xlabel("Conversion")
plt.ylabel("Count")

plt.show()