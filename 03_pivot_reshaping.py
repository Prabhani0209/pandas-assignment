import pandas as pd

print("==================================================")
print("PROGRAM 10: Standard Reshaping (Pages 15-16)")
print("==================================================")
df = pd.DataFrame({
    'A': ['John', 'Boby', 'Mina'],
    'B': ['Masters', 'Graduate', 'Graduate'],
    'C': [27, 23, 21]
})
pivot_simple = df.pivot(index='A', columns='B', values='C')
print(pivot_simple)

print("\n==================================================")
print("PROGRAM 11: Multi-Level Pivot Execution (Page 16)")
print("==================================================")
pivot_multilevel = df.pivot(index='A', columns='B', values=['C', 'A'])
print(pivot_multilevel)

print("\n==================================================")
print("PROGRAM 12: ValueError Handling (Page 17)")
print("==================================================")
df_duplicate = pd.DataFrame({
    'A': ['John', 'John', 'Mina'],
    'B': ['Masters', 'Masters', 'Graduate'],
    'C': [27, 23, 21]
})

try:
    df_duplicate.pivot(index='A', columns='B', values='C')
except ValueError as error:
    print(f"Captured Expected Exception Successfully:\n{error}")
