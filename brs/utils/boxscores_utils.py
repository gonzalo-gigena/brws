from bs4 import BeautifulSoup
import re

from data_types import Location
from constants import TABLE_HEADERS
from utils.common_utils import convert_to_df, remove_elements

def find_boxscores(content, table_id, location, period_type):
    
    pattern = '^box-[a-zA-Z]+-{period_type}-{table_id}'.format(
        period_type=period_type,
        table_id= table_id
    )
    index = 0
    if location == Location.HOME:
        index = -1

    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find_all('table', id=re.compile(pattern))[-1]

    if table_id in TABLE_HEADERS.keys():
        remove_elements(table, 'tr', TABLE_HEADERS[table_id])
    
    df = convert_to_df(table)

    return df