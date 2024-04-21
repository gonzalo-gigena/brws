import re

from brws.library.Row import Row
from brws.library.utils import get_reference


class BasicBoxScoreRow(Row):
    def __init__(self, html):
        self.html = html

    def to_dict(self, game_reference, team, period, starter):
        data = super().to_dict()
        new_data = {
            'Game Reference': game_reference,
            'Team': team,
            'Period': period,
            'Starter': starter,
        }
        new_data.update(data)
        return new_data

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

    def to_dict(self, game_reference, team, period, starter):
        data = super().to_dict()
        new_data = {
            'Game Reference': game_reference,
            'Team': team,
            'Period': period,
            'Starter': starter,
        }
        new_data.update(data)
        return new_data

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

class ByDateRow:
    def __init__(self, html):
        self.html = html

    def to_dict(self):
        tr_elements = self.html.xpath(".//tr")
        firs_tr, second_tr = tr_elements[0], tr_elements[1]

        away_team = self.__get_team(firs_tr)
        away_score = self.__get_score(firs_tr)
        game_reference = get_reference(firs_tr.xpath("./td[contains(@class, 'right gamelink')]/a/@href")[0])

        home_team = self.__get_team(second_tr)
        home_score = self.__get_score(second_tr)
        overtime = second_tr.xpath("./td[contains(@class, 'right')][2]/text()")[0].strip()

        return {
            'Visitor': away_team,
            'Visitor PTS': away_score,
            'Home': home_team,
            'Home PTS': home_score,
            'Game Reference': game_reference,
            'OT': overtime if 'OT' in overtime else None
        }

    def __get_score(self, elem):
        return elem.xpath(".//td[@class='right']")[0].text_content()

    def __get_team(self, elem):
        return get_reference(elem.xpath("./td/a/@href")[0])
class ShotCharRow:
    def __init__(self, html, team):
        self.html = html
        self.team = team

    def to_dict(self):
        style = self.html.get('style')
        tip = self.html.get('tip')
        _class = self.html.get('class').split(' ')

        top_value, left_value = self.__parse_syle(style)
        time_remaining, player_name, distance, points, score = self.__parse_tip(tip)
        period, player_reference, shot = self.__parse_class(_class)

        return {
            'Team': self.team,
            'Player Name': player_name,
            'Player Reference': player_reference,
            'Top': top_value,
            'Left': left_value,
            'Period': f'q{period}' if period < 5 else f'ot{period-4}',
            'Time Remaining': time_remaining,
            'Shot': shot,
            'Distance': distance,
            'Points': points,
            'Score' : score
        }

    def __parse_syle(self, style):
        # "top:38px;left:242px;"
        matches = re.findall(r'\d+', style)

        # Extract the numbers
        top_value = int(matches[0])
        left_value = int(matches[1])
        return top_value, left_value

    def __parse_tip(self, tip):
        #1st quarter, 8:53.0 remaining<br>Jeremy Sochan missed 3-pointer from 27 ft<br>San Antonio tied 4-4
        parts = tip.split('<br>')

        match_time = re.search(r', (\d+:\d+)', parts[0])
        time_remaining = match_time.group(1) if match_time else None

        match_player = re.search(r'(.*?)\s+(?:missed|made)', parts[1])
        match_points = re.search(r'(?:missed|made) (\d+)', parts[1])
        match_distance = re.search(r"from (\d+) ft", parts[1])

        player_name = match_player.group(1) if match_player else None
        points = match_points.group(1) if match_points else None
        distance = match_distance.group(1) if match_distance else None

        match_score = re.search('(\d+-\d+)', parts[2])
        score = match_score.group(1) if match_score else None

        return time_remaining, player_name, distance, points, score

    def __parse_class(self, _class):
        #['tooltip', 'q-1', 'p-davisan02', 'make']
        match_q = re.search(r'q-?(\d+)', _class[1])
        match_p = re.search(r'p-(\w+)', _class[2])

        # Extract the matched substrings
        period = int(match_q.group(1)) if match_q else None
        player_reference = match_p.group(1) if match_p else None
        shot = _class[-1]

        return period, player_reference, shot
