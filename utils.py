from bs4 import BeautifulSoup, Comment
import pandas as pd
from io import StringIO

from team_constants import TABLE_NAME_TO_ID, TABLES_WITH_PLAYOFFS


def remove_comments(content):
    new_content = content.decode('utf-8')  # Decode assuming it's a byte string
    words_to_remove = ['<!--', '-->']

    for word in words_to_remove:
        new_content = new_content.replace(word, '')
    
    return new_content

def convert_to_df(table): 
    table_str = str(table)
    table_io = StringIO(table_str)
    
    df = pd.read_html(table_io)[0]
    # Some tables have empty columns
    df.dropna(how='all', axis=1, inplace=True) 
    set_rank_as_index(df)

    return df

def remove_header(table):
    header = table.find('tr',class_='over_header')
    if header:
        header.decompose()

def set_rank_as_index(df):
    if 'Rk' in df.columns:
        df.set_index('Rk')

def find_table(content, table_name, playoffs=False):
    table_id = 'playoffs_' + TABLE_NAME_TO_ID[table_name] if playoffs else TABLE_NAME_TO_ID[table_name]
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)
    
    #Some tables have multiple headers 
    remove_header(table)
    df = convert_to_df(table)

    return df

def find_all_tables(content, table_name, playoffs):
    data = {}
    for table_name, _ in TABLE_NAME_TO_ID.items():
        print(table_name)
        df_table = find_table(content, table_name)
        data[table_name] = df_table
        if playoffs and table_name in TABLES_WITH_PLAYOFFS:
            try:
                df_table = find_table(content, table_name, playoffs)
                data['playoffs_'+table_name] = df_table
            except:
                pass
    return data