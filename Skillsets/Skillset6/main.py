print("Pandas DataFrames and Series Data Structures")

print("Program Requirements:")
print("Developer: Dorien Fertil")
print("1. Working with pandas DataFrames and Series data structures, for tabular data handling.")
print("2. DataFrame: Two-dimensional labeled data structure (i.e., rows/cols).")
print("3. DataFrame: Series collection. Each column is Series sharing same index.")
print("4. Using multiple conditions: not, and, or.")
print("5. Logical operators, numeric comparisons, counting/comparing NaN/non-NaN values.")

print("Note: not, and, or statements require truth-values.")
print("Pandas requires 'bitwise' (overloaded operators): not (~), and (&), or (|).")

print("\n")

import functions as f

import pandas as pd

df = pd.read_csv('titanic.csv')

print("1. Print pandas version")
print(pd.__version__)

print("\n")

print("2. Display data")
print(df)

print("\n")

print("3. Display type")
print(type(df))

print("\n")

total_passengers = len(df)
print("4. Total number of passengers:", total_passengers)

print("\n")

df['survived'] = df['survived'].map({'yes': 1, 'no': 0})
total_perished = len(df) - df['survived'].sum()
print("5. Total number perished:", total_perished)

print("\n")

df['gender'] = df['gender'].map({'male': 0, 'female': 1})
males_perished = ((df['gender'] == 0) & (df['survived'] == 0)).sum()
print("6. Total males perished:", males_perished)

print("\n")

percentage_males_died = round((males_perished / total_perished) * 100, 2)
print("7. Percentage of males who died from total perished: ", percentage_males_died, "%")

print("\n")

total = f.age_70_or_5(df)
print("8. Total number of passengers older than 70 OR younger than 5:", total)

print("\n")


df['country'] = df['country'].astype(str).str.strip()

unique_countries = df['country'].nunique()
print("9. Total number of unique home countries:", unique_countries)

print("\n")

filtered_unique = df[~df['country'].isin(['England', 'France'])]['country'].nunique()
print("10. Total number of unique home countries, not including England and France:", filtered_unique)
