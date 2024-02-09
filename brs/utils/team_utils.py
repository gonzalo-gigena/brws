from bs4 import BeautifulSoup
from utils.common_utils import find_table

from data_types import TeamTables


def find_all_tables(content):
    data = {}
    for table_id in TeamTables:
        try:
            df_table = find_table(content, table_id)
            data[table_id.name] = df_table
        except:
            pass
    return data