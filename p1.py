import pandas as pd

def read_files(path):
    df = None
    if path.endswith('.csv'):
        df = pd.read_csv(path)
        print("CSV DataFrame:")
        print(df)
    elif path.endswith('.xlsx'):
        df = pd.read_excel(path)
        print("Excel DataFrame:")
        print(df)
    else:
        print("Enter correct format file (.csv or .xlsx)")
    return df

df = read_files(r"C:\Users\HP PAVILION\Desktop\customers.xlsx")
print("Final DataFrame:")
print(df)

a=14
print(a)