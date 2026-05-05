import pandas as pd

df = pd.read_excel('fish_pond_5year_dataset.xlsx')
print('Columns:', df.columns.tolist())
print('Shape:', df.shape)
print('First 5 rows:')
print(df.head())