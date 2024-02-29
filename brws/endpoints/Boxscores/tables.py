from brws.library.base_enum import CustomEnum


class StatsTables(CustomEnum):
    LINE_SCORE = 'line_score'
    FOUR_FACTORS = 'four_factors'
    BASIC = 'basic'
    ADVANCED = 'advanced'


class Period(CustomEnum):
    GAME = 'game'
    Q1 = 'q1'
    Q2 = 'q2'
    H1 = 'h1'
    Q3 = 'q3'
    Q4 = 'q4'
    H2 = 'h2'
    OT = 'ot\d+'
