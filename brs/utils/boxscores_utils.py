from bs4 import BeautifulSoup
import re

from data_types import Location, GameTables, PeriodType
from utils.common_utils import convert_to_df, find_table


def find_all_tables(content):
    data = {}
    
    data[GameTables.LINE_SCORE.value] = find_table(content,GameTables.LINE_SCORE)
    data[GameTables.FOUR_FACTORS.value] = find_table(content,GameTables.FOUR_FACTORS)
    
    for location in Location:
        location_dict = {}
        
        for period_type in PeriodType:
            # Find all available overtimes
            if period_type == PeriodType.OT:
                start = 1
                while True:
                    try:
                        ot = PeriodType.OT.value.format(num=start)
                        ot_boxscore = find_boxscores(content,GameTables.BASIC, location, ot)
                        location_dict[ot] = ot_boxscore
                        start = start + 1
                    except:
                        break
                continue
            # Game has basic and advanced stats
            if period_type == PeriodType.GAME:
                boxscore_advanced = find_boxscores(content,GameTables.ADVANCED, location, period_type)
                boxscore_basic = find_boxscores(content,GameTables.BASIC, location, period_type)
                location_dict[PeriodType.GAME.value] = {
                    GameTables.ADVANCED.name : boxscore_advanced,
                    GameTables.BASIC.name : boxscore_basic,
                }
                continue
            # THis is foe q1, q2, h1, q3, q4 and h2
            boxscore = find_boxscores(content,GameTables.BASIC, location, period_type)
            location_dict[PeriodType.GAME.value] = boxscore

        data[location.value] = location_dict

    return data

def find_boxscores(content, table_id, location, period_type):
    
    pattern = '^box-[a-zA-Z]+-{period_type}-{table_id}'.format(
        period_type=period_type,
        table_id= table_id
    )

    index = 0
    if location == Location.HOME:
        index = -1

    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find_all('table', id=re.compile(pattern))[index]
    
    df = convert_to_df(table)

    return df