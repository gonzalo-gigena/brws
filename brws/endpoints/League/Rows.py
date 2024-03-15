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
            ('Current Season Games', "td[@data-stat='cur_g']", 'text'),
            ('Current Season Wins', "td[@data-stat='cur_w']", 'text'),
            ('Current Season Loses', "td[@data-stat='cur_l']", 'text'),
            ('Regular Season w/Franch Games', "td[@data-stat='fr_g']", 'text'),
            ('Regular Season w/Franch Wins', "td[@data-stat='fr_w']", 'text'),
            ('Regular Season w/Franch Loses', "td[@data-stat='fr_l']", 'text'),
            ('Regular Season Career Games', "td[@data-stat='car_g']", 'text'),
            ('Regular Season Career Wins', "td[@data-stat='car_w']", 'text'),
            ('Regular Season Career Loses', "td[@data-stat='car_l']", 'text'),
            ('Regular Season Career W%', "td[@data-stat='car_wpct']", 'text'),
            ('Current Season Playoffs Games', "td[@data-stat='cur_g_p']", 'text'),
            ('Current Season Playoffs Wins', "td[@data-stat='cur_w_p']", 'text'),
            ('Current Season Playoffs Loses', "td[@data-stat='cur_l_p']", 'text'),
            ('Playoffs w/Franch Games', "td[@data-stat='fr_g_p']", 'text'),
            ('Playoffs w/Franch Wins', "td[@data-stat='fr_w_p']", 'text'),
            ('Playoffs w/Franch Loses', "td[@data-stat='fr_l_p']", 'text'),
            ('Playoffs Career Games', "td[@data-stat='car_g_p']", 'text'),
            ('Playoffs Career Wins', "td[@data-stat='car_w_p']", 'text'),
            ('Playoffs Career Loses', "td[@data-stat='car_l_p']", 'text'),
        ]
        
class ScheduleByMonthRow(Row):
    def __init__(self, html):
        self.html = html
    
    @property
    def columns(self):
        return [
            #TODO find some kind of abbreviation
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
