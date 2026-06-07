import pandas as pd

# Creating a replica dataset matching the exact structure from your class notes
nba_data = {
    'Name': ['Avery Bradley', 'Jae Crowder', 'John Holland', 'R.J. Hunter', 'Jonas Jerebko', 'Amir Johnson', 'Jordan Mickey'],
    'Team': ['Boston Celtics', 'Boston Celtics', 'Boston Celtics', 'Boston Celtics', 'Boston Celtics', 'Boston Celtics', 'Boston Celtics'],
    'Number': [0.0, 99.0, 30.0, 28.0, 8.0, 90.0, 55.0],
    'Position': ['PG', 'SF', 'SG', 'SG', 'PF', 'PF', 'PF'],
    'Age': [25.0, 25.0, 27.0, 22.0, 29.0, 29.0, 21.0],
    'Height': ['6-2', '6-6', '6-5', '6-5', '6-10', '6-9', '6-8'],
    'Weight': [180.0, 235.0, 205.0, 185.0, 231.0, 240.0, 235.0],
    'College': ['Texas', 'Marquette', 'Boston University', 'Georgia State', None, None, 'LSU'],
    'Salary': [7730337.0, 6796117.0, 1200000.0, 1148640.0, 5000000.0, 12000000.0, 1170960.0]
}

# Convert to a DataFrame and write out to a clean local CSV file
df = pd.DataFrame(nba_data)
df.to_csv('nba.csv', index=False)

print("🎉 Successfully generated a clean 'nba.csv' file inside your folder!")
