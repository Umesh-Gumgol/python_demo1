import pandas as pd

#df = pd.read_excel(r"C:\Users\HP PAVILION\Desktop\customers.xlsx")
#print("excel dataframe ")
# print (df)


def read_files(path):
    if path.endswith('.xlsx'):
        df = pd.read_excel(path)
        print("excel format")
        print(df)
    else:
        print("enter correct format")

    return df
df = read_files(r"C:\Users\HP PAVILION\Desktop\customers.xlsx")
print("Final DataFrame:")
print(df)

