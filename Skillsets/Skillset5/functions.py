# functions.py
import pandas as pd

def get_pandas_version():
    return pd.__version__

def load_data(file_path):
    return pd.read_csv(file_path)

def get_dataframe_type(df):
    return type(df)

def get_boolean_data(df):
    return df == False

def get_columns(df):
    return df.columns

def count_large_states(df, column='total square miles', threshold=100_000):
    df[column] = df[column].astype('int64')
    count = (df[column] >= threshold).sum()

def print_boolean_rows(df, column='Population: (2024) estimate', threshold=10_000_000):
    df[column] = df[column].astype(int)
    bool_rows = (df[column] > threshold).astype('int64')

    df['duplicate'] = df['total square miles']

cols = ['total square miles', 'total square km', 
        'Population: (2024) estimate', 'Population: (2020) census', 'duplicate']

df[cols] = df[cols].astype('int64')

your_bool = df[cols] > 999_999_999