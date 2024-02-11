from io import StringIO
import pandas as pd

from brws.library.constants import REMOVE_DEFAULT

pd.set_option('display.max_columns', None)


def convert_to_df(table, extract_links=None, columns=None, remove=REMOVE_DEFAULT):
    for element, attrs in remove:
        remove_elements(table, element, attrs)

    table_str = str(table)
    table_io = StringIO(table_str)
    df = pd.read_html(table_io, extract_links=extract_links)[0]

    if columns:
        df.columns = columns
    else:
        # Remove extra columns
        columns = get_columns(table)
        print(columns)
        for column in df.columns:
            if column not in columns:
                df.drop(columns=[column], inplace=True)

    set_rank_as_index(df)

    return df


def set_rank_as_index(df):
    if 'Rk' in df.columns:
        df.set_index('Rk', inplace=True)


def get_columns(table):
    columns = []
    elements = table.find_all('th', attrs={'scope': 'col'})
    for elem in elements:
        column = elem.text
        columns.append(column)
    return columns


def remove_elements(table, tag, attrs=None):
    elements = table.find_all(tag, attrs=attrs)
    for elem in elements:
        elem.decompose()


def remove_comments(content):
    # Some tables are inside comments
    new_content = content.decode('utf-8')  # Decode assuming it's a byte string
    words_to_remove = ['<!--', '-->']

    for word in words_to_remove:
        new_content = new_content.replace(word, '')

    return new_content
