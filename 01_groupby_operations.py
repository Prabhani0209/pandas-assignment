import pandas as pd

print("==================================================")
print("PROGRAM 1: Basic Groupby & Sum Aggregation (Page 1)")
print("==================================================")
data = {
    'Product_Category': ['Electronics', 'Furniture', 'Electronics', 'Furniture'], 
    'Sales': [500, 250, 300, 100]
}
df = pd.DataFrame(data)
result = df.groupby('Product_Category')['Sales'].sum()
print(result)

print("\n==================================================")
print("PROGRAM 2: Grouping by a Single Column (Page 3)")
print("==================================================")
# Reading strictly from your local CSV file now!
df_nba = pd.read_csv('nba.csv')

team = df_nba.groupby('Team')
print(team.first())

print("\n==================================================")
print("PROGRAM 3: Grouping by Multiple Columns (Page 4)")
print("==================================================")
grouping = df_nba.groupby(['Team', 'Position'])
print(grouping.first())

print("\n==================================================")
print("PROGRAM 4: Multi-Function Aggregation (Page 5)")
print("==================================================")
aggregated_data = df_nba.groupby(['Team', 'Position']).agg(
    total_salary=('Salary', 'sum'),
    avg_salary=('Salary', 'mean'),
    player_count=('Name', 'count')
)
print(aggregated_data)

print("\n==================================================")
print("PROGRAM 5: Group-Specific Transformations (Pages 6-7)")
print("==================================================")
df_nba['Rank within Team'] = df_nba.groupby('Team')['Salary'].transform(lambda x: x.rank(ascending=False))
print(df_nba[['Name', 'Team', 'Salary', 'Rank within Team']])

print("\n==================================================")
print("PROGRAM 6: Filtration Methods (Pages 7-8)")
print("==================================================")
filtered_df = df_nba.groupby('Team').filter(lambda x: x['Salary'].mean() >= 1000000)
print(filtered_df)
