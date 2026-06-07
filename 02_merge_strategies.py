import pandas as pd

# Setup baseline helper function for data generation
def get_merge_datasets():
    data1 = [
        [1, 'Raj', 25],
        [2, 'Sharma', 42],
        [3, 'Saroj', 22],
        [4, 'Raja', 51],
        [5, 'Kajal', 26]
    ]
    df1 = pd.DataFrame(data1, columns=['ID', 'Name', 'Age'])

    data2 = [
        [1, 'Male', 25000],
        [2, 'Male', 42500],
        [3, 'Female', 22300],
        [4, 'Male', 51400],
        [5, 'Female', 26800]
    ]
    df2 = pd.DataFrame(data2, columns=['ID', 'Gender', 'Salary'])
    return df1, df2

df1, df2 = get_merge_datasets()

print("==================================================")
print("PROGRAM 7: Inner, Left, Right, and Outer Joins (Pages 9-11)")
print("==================================================")
print("\n--- Method 1: Inner Merge ---")
print(pd.merge(df1, df2, on='ID', how='inner'))

print("\n--- Method 2: Left Merge ---")
print(pd.merge(df1, df2, on='ID', how='left'))

print("\n--- Method 3: Right Merge ---")
print(pd.merge(df1, df2, on='ID', how='right'))

print("\n--- Method 4: Outer Merge ---")
print(pd.merge(df1, df2, on='ID', how='outer'))

print("\n==================================================")
print("PROGRAM 8: Merging on Multiple Columns (Page 11)")
print("==================================================")
df1['Country'] = ['USA', 'Canada', 'USA', 'Canada', 'USA']
df2['Country'] = ['USA', 'Canada', 'USA', 'Canada', 'Mexico']
multi_col_merge = pd.merge(df1, df2, on=['ID', 'Country'], how='inner')
print(multi_col_merge)

print("\n==================================================")
print("PROGRAM 9: Merging with Mismatched Column Keys (Page 12)")
print("==================================================")
df2_renamed = df2.copy()
df2_renamed.rename(columns={'ID': 'EmployeeID'}, inplace=True)
diff_name_merge = pd.merge(df1, df2_renamed, left_on='ID', right_on='EmployeeID', how='inner')
print(diff_name_merge)
