import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\LENOVO\Documents\Sales_data.csv')

# Basic info
df = df.select_dtypes(include=['number'])
print(df.head())      
print(df.info())        
print(df.describe())    

# Check for null values
print(df.isnull().sum())

# Correlation heatmap
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()



df.hist(figsize=(10,8))
plt.show()

sns.pairplot(df)
plt.show()

