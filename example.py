import pandas as pd

def steph():
    games = pd.read_csv('./games-basic.csv')

    steph = games[games['Player Name'] == 'Stephen Curry']

    steph = steph[steph['Period'] == 'game']

    print(steph['3P'].sum())
