# functions.py
import pandas as pd

def get_pandas_version():
    return pd.__version__

def load_data(file_path):
    return pd.read_csv(file_path)

def get_dataframe_type(df):
    return type(df)

def get_total_passengers(df):
    return len(df)

def map_survived_column(df):
    df['survived'] = df['survived'].map({'yes': 1, 'no': 0})
    return df

def get_total_perished(df):
    return len(df) - df['survived'].sum()

def map_gender_column(df):
    df['gender'] = df['gender'].map({'male': 0, 'female': 1})
    return df

def get_total_males_perished(df):
    return ((df['gender'] == 0) & (df['survived'] == 0)).sum()

def get_percentage_males_perished(males_perished, total_perished):
    return round((males_perished / total_perished) * 100, 2)

def get_elderly_or_young_count(df):
    return ((df['age'] > 70) | (df['age'] < 5)).sum()

def age_70_or_5(df, age_column='age'):
    valid_ages = df[age_column].dropna()
    condition = (valid_ages < 5) | (valid_ages > 70)
    return condition.sum()

