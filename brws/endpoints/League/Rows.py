from brws.library.utils import get_reference, get_date
from brws.library.Row import Row

class CoachesRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            #TODO find some kind of abbreviation
            ('Coach Name', "th[@data-stat='coach']"),
            ('Coach Reference', "th[@data-stat='coach']/a/@href", get_reference),
            ('Team', "td[@data-stat='team']"),
            ('Seasons w/Franch', "td[@data-stat='seas_num_franch']"),
            ('Seasons Overall', "td[@data-stat='seas_num_overall']"),
            ('Current Season F', "td[@data-stat='cur_g']"),
            ('Current Season W', "td[@data-stat='cur_w']"),
            ('Current Season L', "td[@data-stat='cur_l']"),
            ('Regular Season w/Franch G', "td[@data-stat='fr_g']"),
            ('Regular Season w/Franch W', "td[@data-stat='fr_w']"),
            ('Regular Season w/Franch L', "td[@data-stat='fr_l']"),
            ('Regular Season Career G', "td[@data-stat='car_g']"),
            ('Regular Season Career W', "td[@data-stat='car_w']"),
            ('Regular Season Career L', "td[@data-stat='car_l']"),
            ('Regular Season Career W%', "td[@data-stat='car_wpct']"),
            ('Current Season Playoffs G', "td[@data-stat='cur_g_p']"),
            ('Current Season Playoffs W', "td[@data-stat='cur_w_p']"),
            ('Current Season Playoffs L', "td[@data-stat='cur_l_p']"),
            ('Playoffs w/Franch G', "td[@data-stat='fr_g_p']"),
            ('Playoffs w/Franch W', "td[@data-stat='fr_w_p']"),
            ('Playoffs w/Franch L', "td[@data-stat='fr_l_p']"),
            ('Playoffs Career G', "td[@data-stat='car_g_p']"),
            ('Playoffs Career W', "td[@data-stat='car_w_p']"),
            ('Playoffs Career L', "td[@data-stat='car_l_p']"),
        ]

class IndexRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Season', "th[@data-stat='season']/a"),
            ('League', "td[@data-stat='lg_id']/a"),
            ('Champion', "td[@data-stat='champion']/a/@href", get_reference),
            ('MVP', "td[@data-stat='mvp']/a/@href", lambda x: get_reference(x, 'player')),
            ('Rookie of the Year', "td[@data-stat='roy']/a/@href", lambda x: get_reference(x, 'player')),
            ('Points', "td[@data-stat='pts_leader_name']/a/@href", lambda x: get_reference(x, 'player')),
            ('Rebounds', "td[@data-stat='trb_leader_name']/a/@href", lambda x: get_reference(x, 'player')),
            ('Assists', "td[@data-stat='ast_leader_name']/a/@href", lambda x: get_reference(x, 'player')),
            ('Win Shares', "td[@data-stat='ws_leader_name']/a/@href", lambda x: get_reference(x, 'player')),
        ]

class RookiesRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Rk', "th[@data-stat='ranker']"),
            ('Player Name', "td[@data-stat='player']"),
            ('Player Reference', "td[@data-stat='player']", 'data-append-csv'),
            ('Debut', "td[@data-stat='debut']", 'csk'),
            ('Age', "td[@data-stat='age']"),
            ('Years', "td[@data-stat='years']"),
            ('G', "td[@data-stat='g']"),
            ('MP', "td[@data-stat='mp']"),
            ('FG', "td[@data-stat='fg']"),
            ('FGA', "td[@data-stat='fga']"),
            ('3P', "td[@data-stat='fg3']"),
            ('3P', "td[@data-stat='fg3a']"),
            ('FT', "td[@data-stat='ft']"),
            ('FTA', "td[@data-stat='fta']"),
            ('ORB', "td[@data-stat='orb']"),
            ('TRB', "td[@data-stat='trb']"),
            ('AST', "td[@data-stat='ast']"),
            ('STL', "td[@data-stat='stl']"),
            ('BLK', "td[@data-stat='blk']"),
            ('TOV', "td[@data-stat='tov']"),
            ('PF', "td[@data-stat='pf']"),
            ('PTS', "td[@data-stat='pts']"),
            ('FG%', "td[@data-stat='fg_pct']"),
            ('3P%', "td[@data-stat='fg3_pct']"),
            ('FT%', "td[@data-stat='ft_pct']"),
            ('MP PG', "td[@data-stat='mp_per_g']"),
            ('PTS PG', "td[@data-stat='pts_per_g']"),
            ('TRB PG', "td[@data-stat='trb_per_g']"),
            ('AST PG', "td[@data-stat='ast_per_g']"),
            ('STL PG', "td[@data-stat='stl_per_g']"),
            ('BLK PG', "td[@data-stat='blk_per_g']"),
        ]
