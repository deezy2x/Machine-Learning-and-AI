print("Pandas DataFrames and Series Data Structures")

print("\n")

print("Program Requirements:")
print("Developer: Dorien Fertil")
print("1. Working with pandas DataFrames and Series data structures, for tubular data handling.")
print("2. DataFrame: Two-dimensional labeled data structure (i.e., rows/cols).")
print("3. DataFrame: Series Collection. Each column is Series sharing same index.")
print("4. Isolating rows and columns.")
print("5. Series: One-dimensional labeled array.")
print("6. Working with boolean data.")

import pandas as pd
df = pd.read_csv('us_data.csv')

print("\n")

print("1. Print pandas version")
print(pd.__version__)

print("\n")

print("2. Display data:")
print(df)

print("\n")

print("3. Display type:")
print(type(df))

print("\n")

bool_df = pd.DataFrame(False, index=df.index, columns=df.columns)
bool_df.loc[:, 'Abbreviations'] = False
bool_df.at[7, 'Abbreviations'] = True
print("4. Print boolean data:")
print(bool_df)

print("\n")

print("5. Display type:")
print(type(df))

print("\n")

print("6. Print boolean cols")
print(df.columns)

print("\n")

df['total square miles'] = df['total square miles'].astype(int)
bool_rows = (df['total square miles'] == 2489).astype('int64')
bool_rows.name = None
print("7. Print boolean rows")
print(bool_rows)

print("\n")

print("8. Display type:")
print(type(bool_rows))

print("\n")

print("9. Print boolean total:")
print(bool_rows.sum())

print("\n")

print("10. Print display type:")
print(type(bool_rows.iloc[7]))

print("\n")

square_miles_series = df['total square miles'].astype('int64')
print("11. Print Square Miles as Series:")
print(square_miles_series)

print("\n")

print("12. Display type:")
print(type(square_miles_series))

print("\n")

df['total square miles'] = df['total square miles'].astype('int64')
count = (df['total square miles'] >= 100_000).sum()
print("13. Print number of states with 100,000 or more square miles:")
print(count)

print("\n")

print("14. Display type:")
print(type(count))

print("\n")


df['duplicate column'] = df['total square miles']

cols = ['total square miles', 'total square km', 
        'Population: (2024) estimate', 'Population: (2020) census', 'duplicate column']

# Ensure all are numeric
df[cols] = df[cols].astype('int64')

# Initialize all to False
your_bool = pd.DataFrame(False, index=df.index, columns=cols)
your_bool.at[7, 'total square km'] = True
print("15. Display your_bool type")
print(type(your_bool))
print("\n")


print("16. Display your_bool type using 'values' attribute:")
print(your_bool.values)

print("\n")

print("17. Display NumPy array using 'values' attribute:")
print(your_bool.values)
print("\n")

print("18. Print total number of states with two-letter abbreviations ==to 'DE':")
print("Note: Calling sum() method of ndarray calculates sum across entire array.")
print((df['Abbreviations'] == 'DE').sum())