import pandas as pd

def data_exploration(df):
  # data_exploration
    
  print('Head:')
  print(df.head())
  print('Info:')
  print(df.info())
  print('Shape:')
  print(df.shape)
  print('Describe:')
  print(df.describe(include='all'))
  print('Isna:')
  print(df.isna().sum())

