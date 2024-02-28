import math

def check_row_tuples(df, columns, expected):
    assert len(columns) == len(expected)
    for i, column in enumerate(columns):
        assert df[column][0] == expected[i]

def check_row(df, columns, expected):
    assert len(columns) == len(expected)
    for i, column in enumerate(columns):
        print(df[column], expected[i], i)
        assert df[column] == expected[i]

def check_row_with_nan(df, columns, expected, nans):
    assert len(columns) == len(expected)
    for i, column in enumerate(columns):
        if i in nans:
            continue
        print(df[column], expected[i], i)
        assert df[column] == expected[i]
    for nan_elem in nans:
        assert math.isnan(df[columns[nan_elem]])
        assert math.isnan(expected[nan_elem])

def check_columns(columns, expected):
    assert len(columns) == len(expected)
    for column in columns:
        assert column in expected

def check_tables(tables, expected):
    assert len(tables) == len(expected)

    for table in tables:
        assert table in expected
