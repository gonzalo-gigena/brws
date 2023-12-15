from bs4 import BeautifulSoup
from utils.common_utils import remove_elements, convert_to_df

from constants import TEAM_TABLES_WITH_PLAYOFFS, TEAM_TABLE_NAME_TO_ID


def find_table(content, table_name, playoffs=False):
    table_id = 'playoffs_' + TEAM_TABLE_NAME_TO_ID[table_name] if playoffs else TEAM_TABLE_NAME_TO_ID[table_name]
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)
    
    #Some tables have multiple headers 
    remove_elements(table, 'tr', 'over_header')
    df = convert_to_df(table)

    return df

def find_all_tables(content, table_name, playoffs):
    data = {}
    for table_name, _ in TEAM_TABLE_NAME_TO_ID.items():
        df_table = find_table(content, table_name)
        data[table_name] = df_table
        if playoffs and table_name in TEAM_TABLES_WITH_PLAYOFFS:
            try:
                df_table = find_table(content, table_name, playoffs)
                data['playoffs_'+table_name] = df_table
            except:
                pass
    return data