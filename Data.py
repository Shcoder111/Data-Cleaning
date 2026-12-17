import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'Name':['Nitiesh', 'Peter', None, 'Tom', 'Andrew'],
    'Age':[20, None, 22, None, 25],
    'Marks':[80, 90, None, 85, 95]
})

print(df.head())
print(df.isnull().sum())
sns.heatmap(df.isnull(), cbar=False)

df = df.dropna(how= "all")
df = df.bfill()
df_dropped = df.dropna()
print(df_dropped)