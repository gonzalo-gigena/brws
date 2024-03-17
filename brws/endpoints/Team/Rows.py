from brws.library.Row import Row
from brws.library.utils import get_reference

import lxml.html
class IndexRow(Row):
    def __init__(self, html):
        self.html = html

    def extract_coaches(self, element):
        a_elements = element.xpath('.//a')
        for a_element in a_elements:
            print(lxml.html.tostring(a_element))
        return ','.join([get_reference(a_element.get('href')) for a_element in a_elements])

    @property
    def columns(self):
        return [
            ('Season', "th[@data-stat='season']/a", 'text'),
            ('League', "td[@data-stat='lg_id']/a", 'text'),
            ('W', "td[@data-stat='wins']", 'text'),
            ('L', "td[@data-stat='losses']", 'text'),
            ('W/L%', "td[@data-stat='win_loss_pct']", 'text'),
            ('Finish', "td[@data-stat='rank_team']", 'text'),
            ('SRS', "td[@data-stat='srs']", 'text'),
            ('Pace', "td[@data-stat='pace']", 'text'),
            ('Rel Pace', "td[@data-stat='pace_rel']", 'text'),
            ('ORtg', "td[@data-stat='off_rtg']", 'text'),
            ('Rel ORtg', "td[@data-stat='off_rtg_rel']", 'text'),
            ('DRtg', "td[@data-stat='def_rtg']", 'text'),
            ('Rel DRtg', "td[@data-stat='def_rtg_rel']", 'text'),
            ('Playoffs', "td[@data-stat='rank_team_playoffs']", 'text'),
            ('Coaches', "td[@data-stat='coaches']", 'func', self.extract_coaches),
            ('Top Ws', "td[@data-stat='top_ws']/a/@href", 'func', lambda x: get_reference(x, 'player')),
        ]

class HonorsRow(Row):
    def __init__(self, html):
        self.html = html

    def extract_players_reference(self, elements):
        return ','.join([get_reference(element.get('href'), 'player') for element in elements])

    def extract_players_name(self, elements):
        return ','.join([element.text for element in elements])

    @property
    def columns(self):
        return [
            ('Type', "caption[@class='poptip']", 'text'),
            ('Player Name', './/a', 'func', self.extract_players_name),
            ('Player Reference', './/a', 'func', self.extract_players_reference),
        ]

class FranchiseRow(Row):
    def __init__(self, html):
        self.html = html
    
    def to_dict(self, active):
        data = super().to_dict()
        data.update({
            'Active': active
        })
        return data
    
    @property
    def columns(self):
        return [
            ('Franchise', "th[@data-stat='franch_name' or @data-stat='team_name']", 'text'),
            ('League', "td[@data-stat='lg_id']", 'text'),
            ('From', "td[@data-stat='year_min']", 'text'),
            ('To', "td[@data-stat='year_max']", 'text'),
            ('Years', "td[@data-stat='years']", 'text'),
            ('G', "td[@data-stat='g']", 'text'),
            ('W', "td[@data-stat='wins']", 'text'),
            ('L', "td[@data-stat='losses']", 'text'),
            ('W/L%', "td[@data-stat='win_loss_pct']", 'text'),
            ('Playoffs', "td[@data-stat='years_playoffs']", 'text'),
            ('Div', "td[@data-stat='years_playoffs']", 'years_division_champion'),
            ('Conf', "td[@data-stat='years_playoffs']", 'years_conference_champion'),
            ('Champ', "td[@data-stat='years_playoffs']", 'years_league_champion'),
        ]
