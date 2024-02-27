import matplotlib.pyplot as plt

from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.League.Rookies import Rookies
from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.types_ import PlayerStatsTables, Leagues, RookiesTables
from brws.library.utils import get_leagues
from utils import req

def get_stats():
    num_requests = 0
    for year in range(1947, 2025):
        my_leagues = get_leagues(year)
        for league in my_leagues:
            for table in PlayerStatsTables:
                try:
                    num_requests = req(num_requests)
                    PlayerStats(league, year, table, load=False)
                    print(league, year, table)
                except Exception as e:
                    print(e)

def iamge_plot():
    shotChart = ShotChart('202310240DEN', load=True)
    tables = shotChart.get_tables()
    df = shotChart.get_table('LAL')    
    
    width = 500
    height = 472

    player = 'LeBron James'
    lebron = df[df['Player Name'] == player] 
    x_missed, y_missed, x_made, y_made = [], [], [], []
    offset_x = 9.61/2
    offset_y = 9
    for index in lebron.index:
        y = height-(df['Top'][index]) - offset_y
        x = df['Left'][index] + offset_x
        if df['Shot'][index] == 'miss':
            y_missed.append(y)
            x_missed.append(x)
        else:
            y_made.append(y)
            x_made.append(x)

    img = plt.imread('nbahalfcourt.png')
    
    # Plot the shots
    plt.imshow(img, extent=[0, width, 0, height])
    plt.scatter(x_missed, y_missed, marker='x' ,c='red', s=20, alpha=0.7)
    plt.scatter(x_made, y_made, marker='.',s=20, c='green')
    plt.title(player)
    plt.axis('off')
    plt.show()

    
if __name__ == '__main__':
    #iamge_plot()
    rookies = Rookies(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 1957, RookiesTables.ROOKIE_SEASON, load=True)
    print(rookies.get_table())
    