import pandas as pd
from io import StringIO

desired_width = 320
pd.set_option('display.width', desired_width)
pd.set_option('display.max_columns', 10)


def convert_to_df(table, config):
    table_str = str(table)
    table_io = StringIO(table_str)

    df = pd.read_html(table_io)[0]
    # Assign new name to columns
    new_colums = config['columns'].split(',')
    df.columns = new_colums

    # Drop columns with name '-'
    if config['drop'] != '':
        df = df.drop(columns=config['drop'])

    set_rank_as_index(df)

    return df


def set_rank_as_index(df):
    if 'Rk' in df.columns:
        df.set_index('Rk', inplace=True)


def get_columns(table):
    columns = []
    elements = table.find_all('th', attrs={"scope": "col"})
    for elem in elements:
        column = elem.text
        if column == '\xa0':
            columns.append('-')
        else:
            columns.append(column)
    return ','.join(columns)


def remove_elements(table, tag, class_):
    elements = table.find_all(tag, class_=class_)
    for elem in elements:
        elem.decompose()


def remove_comments(content):
    # Some tables are inside comments
    new_content = content.decode('utf-8')  # Decode assuming it's a byte string
    words_to_remove = ['<!--', '-->']

    for word in words_to_remove:
        new_content = new_content.replace(word, '')

    return new_content
