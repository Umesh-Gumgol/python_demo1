"""file reads from different files using pandas dt"""
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_rows,', None)

df = pd.read_excel(r"C:\Users\HP PAVILION\Desktop\customers.xlsx")
print("excel dataframe")
print(df)

print('#'*100)

df1 = pd.read_csv(r"C:\Users\HP PAVILION\Desktop\customers.csv")
print("csv dataframe")
print(df1)

def read_files(path):
    df = None
    if path.endswith('.csv'):
        df = pd.read_csv(path)
        print(df)
    elif path.endswith('.xlsx'):
        df = pd.read_excel(path)
        print(df)
    elif path.endswith('parquet'):
        df = pd.read_parquet(path)
        print(df)
    else:
        print("enter correct format file")
    return df