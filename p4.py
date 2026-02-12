import pandas as pd
from pandasql import sqldf  # allows you to run SQL on pandas DataFrames

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_rows', None)

# Step 1: Read validation Excel file
validation_df = pd.read_excel(r"C:\Users\HP PAVILION\Desktop\validation_files.xlsx")
print("Validation DataFrame:")
print(validation_df)

# Step 2: Define function to read files (CSV or Excel)
def read_files(path):
    df = None
    if path.endswith('.csv'):
        df = pd.read_csv(path)
    elif path.endswith('.xlsx'):
        df = pd.read_excel(path)
    else:
        print("Enter correct format file (.csv or .xlsx)")
    return df

# Step 3: Count check (similar to COUNT(*) comparison in Oracle SQL)
def count_check(source_df, target_df):
    src_count = source_df.shape[0]
    tgt_count = target_df.shape[0]

    print(f"Source count = {src_count}")
    print(f"Target count = {tgt_count}")

    if src_count == tgt_count:
        print("✅ Source and Target counts match")
    else:
        print("❌ Source and Target counts do NOT match")

# Step 4: Duplicate check (like GROUP BY + HAVING COUNT(*) > 1 in SQL)
def duplicate_check(target_df, column):
    col = ', '.join([c.strip() for c in column.split(',')])

    query = f"""
        SELECT {col}, COUNT(*) AS cnt
        FROM target_df
        GROUP BY {col}
        HAVING COUNT(*) > 1
    """
    duplicate = sqldf(query, locals())

    if duplicate.empty:
        print("✅ No duplicate records found")
    else:
        print("❌ Duplicate records found:")
        print(duplicate.head(5))
    return duplicate

# Step 5: Iterate each row from validation Excel
for index, row in validation_df.iterrows():
    print(f"\nProcessing Row {index + 1}")
    print("Source Path:", row['source_path'])
    print("Target Path:", row['target_path'])

    # Read source and target
    src_df = read_files(row['source_path'])
    tgt_df = read_files(row['target_path'])

    # Perform validations
    if src_df is not None and tgt_df is not None:
        count_check(src_df, tgt_df)
        duplicate_check(tgt_df, row['keycolumn'])
