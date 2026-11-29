import pandas as pd
print("---part1: PANDA SERIES----")
scores = [98500,87200,76400,65100,54800]
players = pd.Series(scores,index=["nightfox",'lclc','technical guru','ujjwal','mythpat'])
print(players)
print()
print("---PART2: DATA FRAME----")
data = {
    'player':["nightfox",'lclc','technical guru','ujjwal','mythpat'],
    'Level':[42,38,35,30,27],
    'score:':[98500,87200,76400,65100,54800],
    "wins":[210,185,162,140,118]
}
df = pd.DataFrame(data)
print(df)
print()
print("----PART 3 : ACCESSING ROWS----")
print('Row 0 (top player):')
print(df.loc[0])
print()
print('---PART 4 : READING CV FILR----')
full_df = pd.read_csv('leaderboard.csv')
print('First 5 rows(head):')
print(full_df.head())
print()
print('last 3 rows(tail):')
print(full_df.tail(3))
print()
print('dataset info'())
print()
print("---Part 5: cleaning data---")
print('rowswith missing values remoned(dropna):')
cleam_df  = full_df.dropna()
print()
print('Missing Values Filled With 0 (fill na):')
filled_df = full_df.fillna(0)
print(filled_df.to_string())

