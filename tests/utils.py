def check_row_tuples(df, columns, expected):
    assert len(columns) == len(expected)
    for i in range(len(columns)):
        assert df[columns[i]][0] == expected[i]

def check_row(df, columns, expected):
    assert len(columns) == len(expected)
    for i in range(len(columns)):
        assert df[columns[i]] == expected[i]

def check_columns(columns, expected):
    assert len(columns) == len(expected)
    for column in columns:
        assert column in expected

def check_tables(tables, expected):
    assert len(tables) == len(expected)

    for table in tables:
        assert table in expected
    