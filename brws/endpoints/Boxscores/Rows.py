from brws.library.Row import Row


class BasicBoxScoreRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Player Name', "th[@data-stat='player']", 'text'),
            ('Player Reference', "th[@data-stat='player']", 'get', 'data-append-csv'),
            ('MP', "td[@data-stat='mp']", 'text'),
            ('FG', "td[@data-stat='fg']", 'text'),
            ('FGA', "td[@data-stat='fga']", 'text'),
            ('FG%', "td[@data-stat='fg_pct']", 'text'),
            ('3P', "td[@data-stat='fg3']", 'text'),
            ('3PA', "td[@data-stat='fg3a']", 'text'),
            ('3P%', "td[@data-stat='fg3_pct']", 'text'),
            ('FT', "td[@data-stat='ft']", 'text'),
            ('FTA', "td[@data-stat='fta']", 'text'),
            ('FT%', "td[@data-stat='ft_pct']", 'text'),
            ('ORB', "td[@data-stat='orb']", 'text'),
            ('DRB', "td[@data-stat='drb']", 'text'),
            ('TRB', "td[@data-stat='trb']", 'text'),
            ('AST', "td[@data-stat='ast']", 'text'),
            ('STL', "td[@data-stat='stl']", 'text'),
            ('BLK', "td[@data-stat='blk']", 'text'),
            ('TOV', "td[@data-stat='tov']", 'text'),
            ('PF', "td[@data-stat='pf']", 'text'),
            ('PTS', "td[@data-stat='pts']", 'text'),
            ('+/-', "td[@data-stat='plus_minus']", 'text'),
            ('Reason', "td[@data-stat='reason']", 'text'),
        ]

class AdvancedBoxScoreRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Player Name', "th[@data-stat='player']", 'text'),
            ('Player Reference', "th[@data-stat='player']", 'get', 'data-append-csv'),
            ('MP', "td[@data-stat='mp']", 'text'),
            ('TS%', "td[@data-stat='ts_pct']", 'text'),
            ('eFG%', "td[@data-stat='efg_pct']", 'text'),
            ('3PAr%', "td[@data-stat='fg3a_per_fga_pct']", 'text'),
            ('FTr', "td[@data-stat='fta_per_fga_pct']", 'text'),
            ('ORB%', "td[@data-stat='orb_pct']", 'text'),
            ('DRB%', "td[@data-stat='drb_pct']", 'text'),
            ('TRB%', "td[@data-stat='trb_pct']", 'text'),
            ('AST%', "td[@data-stat='ast_pct']", 'text'),
            ('STL%', "td[@data-stat='stl_pct']", 'text'),
            ('BLK%', "td[@data-stat='blk_pct']", 'text'),
            ('TOV%', "td[@data-stat='tov_pct']", 'text'),
            ('USG%', "td[@data-stat='usg_pct']", 'text'),
            ('ORtg', "td[@data-stat='off_rtg']", 'text'),
            ('DRtg', "td[@data-stat='def_rtg']", 'text'),
            ('BPM', "td[@data-stat='bpm']", 'text'),
            ('Reason', "td[@data-stat='reason']", 'text'),
        ]
