import pandas as pd


pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_rows', None)

# Step 1: Read validation Excel file
validation_df = pd.read_excel(r"C:\Users\HP PAVILION\Desktop\validation_files.xlsx")
print("Validation DataFrame:")
print(validation_df)

# Step 2: Define function to read any file
def read_files(path):
    df = None
    if path.endswith('.csv'):
        df = pd.read_csv(path)
    elif path.endswith('.xlsx'):
        df = pd.read_excel(path)
    else:
        print("Enter correct format file (only .csv or .xlsx supported)")
    return df

# Step 3: Define function to compare counts
def count_check(source_df, target_df):
    src_count = source_df.shape[0]
    tgt_count = target_df.shape[0]

    print(f"Source count: {src_count}")
    print(f"Target count: {tgt_count}")

    if src_count == tgt_count:
        print("✅ Source and Target counts match")
    else:
        print("❌ Source and Target counts do NOT match")

# Step 4: Loop through validation file and process each row
for index, row in validation_df.iterrows():
    print(f"\nProcessing Row {index + 1}")
    print("Source Path:", row['source_path'])
    print("Target Path:", row['target_path'])

    src_df = read_files(row['source_path'])
    tgt_df = read_files(row['target_path'])

    if src_df is not None and tgt_df is not None:
        count_check(src_df, tgt_df)




