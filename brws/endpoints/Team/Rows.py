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
            ('Season', "th[@data-stat='season']/a"),
            ('League', "td[@data-stat='lg_id']/a"),
            ('W', "td[@data-stat='wins']"),
            ('L', "td[@data-stat='losses']"),
            ('W/L%', "td[@data-stat='win_loss_pct']"),
            ('Finish', "td[@data-stat='rank_team']"),
            ('SRS', "td[@data-stat='srs']"),
            ('Pace', "td[@data-stat='pace']"),
            ('Rel Pace', "td[@data-stat='pace_rel']"),
            ('ORtg', "td[@data-stat='off_rtg']"),
            ('Rel ORtg', "td[@data-stat='off_rtg_rel']"),
            ('DRtg', "td[@data-stat='def_rtg']"),
            ('Rel DRtg', "td[@data-stat='def_rtg_rel']"),
            ('Playoffs', "td[@data-stat='rank_team_playoffs']"),
            ('Coaches', "td[@data-stat='coaches']", self.extract_coaches),
            ('Top Ws', "td[@data-stat='top_ws']/a/@href", lambda x: get_reference(x, 'player')),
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
            ('Type', "caption[@class='poptip']"),
            ('Player Name', './/a', self.extract_players_name),
            ('Player Reference', './/a', self.extract_players_reference),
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
            ('Franchise', "th[@data-stat='franch_name' or @data-stat='team_name']"),
            ('League', "td[@data-stat='lg_id']"),
            ('From', "td[@data-stat='year_min']"),
            ('To', "td[@data-stat='year_max']"),
            ('Years', "td[@data-stat='years']"),
            ('G', "td[@data-stat='g']"),
            ('W', "td[@data-stat='wins']"),
            ('L', "td[@data-stat='losses']"),
            ('W/L%', "td[@data-stat='win_loss_pct']"),
            ('Playoffs', "td[@data-stat='years_playoffs']"),
            ('Div', "td[@data-stat='years_division_champion']"),
            ('Conf', "td[@data-stat='years_conference_champion']"),
            ('Champ', "td[@data-stat='years_league_champion']"),
        ]
