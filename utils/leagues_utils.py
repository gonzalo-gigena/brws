from bs4 import BeautifulSoup

from utils.common_utils import convert_to_df

def find_table(content, table_id, remove=None):
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)

    #remove elements inside the table 
    if remove:
        remove(table)
    
    df = convert_to_df(table)

    return df