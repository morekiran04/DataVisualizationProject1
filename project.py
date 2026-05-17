import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv('tips.csv')

# Show first 5 rows
print(data.head())

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Remove duplicates
data = data.drop_duplicates()

# Dataset information
print("\nDataset Info:")
print(data.info())

# Bar Chart
plt.figure(figsize=(6,4))
sns.countplot(x='day', data=data)
plt.title('Customers by Day')
plt.show()

# Pie Chart
data['sex'].value_counts().plot.pie(autopct='%1.1f%%')
plt.title('Gender Distribution')
plt.ylabel('')
plt.show()

# Histogram
plt.figure(figsize=(6,4))
sns.histplot(data['total_bill'], bins=10)
plt.title('Total Bill Distribution')
plt.show()