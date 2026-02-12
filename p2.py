
import pandas as pd

pd.set_option('display.max_columns',None)
pd.set_option('display.width',2000)
pd.set_option('display.max_rows',None)

validation_df = pd.read_excel(r"C:\Users\HP PAVILION\Desktop\validation_files.xlsx")
print("csv dataframe")
print(validation_df)

# read row wise use iterrows()
for index, row in validation_df.iterrows():
    print("source dataframe")
    print(row['source_path'])
    print("target dataframe")
    print(row['target_path'])


    def read_files(path):
        df = None
        if path.endswith('.csv'):
            df = pd.read_csv(path)
            print(df)
        elif path.endswith('.xlsx'):
            df = pd.read_excel(path)
            print(df)
        else:
            print("enter correct format file")
            df=df
        return df

# 3. read all the paths for source dataframe and target dataframe

src_df = read_files(path = row['source_path'])
#print("source dataframe")
#print(src_df)

tgt_df = read_files(path = row['target_path'])
#print("source dataframe")
#print(tgt_df)


def count_check (source_df,target_df):
    src_count = source_df.shape[0]
    print("src_count is ",src_count)
    tgt_count = target_df.shape[0]
    print("tgt_count is ", tgt_count)

    if src_count == tgt_count:
        print("source and target count match")

    else:
        print("source and target count not match")
def duplicate_check(target_df,column):
    col=','.join([f"{col.strip()}"for col in column.split(',')])
    duplicate = sqldf(f"select{col},count(*) from target_df group by ")
    if duplicate.empty:
        print("no duplicate records found")

    else:
        print("duplicate records found")
        print("duplicate records are", duplicate.head(2))
        return duplicate


        count_check(source_df=src_df,target_df=tgt_df)

        duplicate_check(target_df=tgt_df, column = row['key column'])
