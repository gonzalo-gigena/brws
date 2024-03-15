from brws.library.utils import get_reference, get_date
from brws.library.Row import Row

class CoachesRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            #TODO find some kind of abbreviation
            ('Coach Name', "th[@data-stat='coach']", 'text'),
            ('Coach Reference', "th[@data-stat='coach']/a/@href", 'func', get_reference),
            ('Team', "td[@data-stat='team']", 'text'),
            ('Seasons w/Franch', "td[@data-stat='seas_num_franch']", 'text'),
            ('Seasons Overall', "td[@data-stat='seas_num_overall']", 'text'),
            ('Current Season F', "td[@data-stat='cur_g']", 'text'),
            ('Current Season W', "td[@data-stat='cur_w']", 'text'),
            ('Current Season L', "td[@data-stat='cur_l']", 'text'),
            ('Regular Season w/Franch G', "td[@data-stat='fr_g']", 'text'),
            ('Regular Season w/Franch W', "td[@data-stat='fr_w']", 'text'),
            ('Regular Season w/Franch L', "td[@data-stat='fr_l']", 'text'),
            ('Regular Season Career G', "td[@data-stat='car_g']", 'text'),
            ('Regular Season Career W', "td[@data-stat='car_w']", 'text'),
            ('Regular Season Career L', "td[@data-stat='car_l']", 'text'),
            ('Regular Season Career W%', "td[@data-stat='car_wpct']", 'text'),
            ('Current Season Playoffs G', "td[@data-stat='cur_g_p']", 'text'),
            ('Current Season Playoffs W', "td[@data-stat='cur_w_p']", 'text'),
            ('Current Season Playoffs L', "td[@data-stat='cur_l_p']", 'text'),
            ('Playoffs w/Franch G', "td[@data-stat='fr_g_p']", 'text'),
            ('Playoffs w/Franch W', "td[@data-stat='fr_w_p']", 'text'),
            ('Playoffs w/Franch L', "td[@data-stat='fr_l_p']", 'text'),
            ('Playoffs Career G', "td[@data-stat='car_g_p']", 'text'),
            ('Playoffs Career W', "td[@data-stat='car_w_p']", 'text'),
            ('Playoffs Career L', "td[@data-stat='car_l_p']", 'text'),
        ]

class ScheduleByMonthRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Date', "th[@data-stat='date_game']/a/@href", 'func', get_date),
            ('Start (ET)', "td[@data-stat='game_start_time']", 'text'),
            ('Visitor', "td[@data-stat='visitor_team_name']/a/@href", 'func', get_reference),
            ('Visitor PTS', "td[@data-stat='visitor_pts']", 'int'),
            ('Home', "td[@data-stat='home_team_name']/a/@href", 'func', get_reference),
            ('Home PTS', "td[@data-stat='home_pts']", 'int'),
            ('Game Reference', "td[@data-stat='box_score_text']/a/@href", 'func', get_reference),
            ('OT', "td[@data-stat='overtimes']", 'text'),
            ('Attendance', "td[@data-stat='attendance']", 'text'),
            ('Arena', "td[@data-stat='arena_name']", 'text'),
        ]

class LeadersRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Type', "caption[@class='poptip']", 'text'),
            ('Player Name', "tr[@class='first_place']/td[@class='who']/a", 'text'),
            ('Player Name', "tr[@class='first_place']/td[@class='who']/a", 'text'),
            ('Player Reference', "tr[@class='first_place']/td[@class='who']/a/@href", 'func', lambda x : get_reference(x, 'player')),
            ('Value', "tr[@class='first_place']/td[@class='value']", 'text'),
        ]

class IndexRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Season', "th[@data-stat='season']/a", 'text'),
            ('League', "td[@data-stat='lg_id']/a", 'text'),
            ('Champion', "td[@data-stat='champion']/a/@href", 'func', get_reference),
            ('MVP', "td[@data-stat='mvp']/a/@href", 'func', lambda x: get_reference(x, 'player')),
            ('Rookie of the Year', "td[@data-stat='roy']/a/@href", 'func', lambda x: get_reference(x, 'player')),
            ('Points', "td[@data-stat='pts_leader_name']/a/@href", 'func', lambda x: get_reference(x, 'player')),
            ('Rebounds', "td[@data-stat='trb_leader_name']/a/@href", 'func', lambda x: get_reference(x, 'player')),
            ('Assists', "td[@data-stat='ast_leader_name']/a/@href", 'func', lambda x: get_reference(x, 'player')),
            ('Win Shares', "td[@data-stat='ws_leader_name']/a/@href", 'func', lambda x: get_reference(x, 'player')),
        ]
