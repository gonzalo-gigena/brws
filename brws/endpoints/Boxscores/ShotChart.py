import re
import pandas as pd

from brws.library.response import Response
from brws.library.endpoint import Endpoint


class ShotChartResponse(Response):
    def process_data(self, **kwargs):
        pattern = '^shots-[A-Za-z]+'
        data = {}
        shot_divs = self._find_elements('div', {'id': re.compile(pattern)})
        for team_shot_div in shot_divs:
            team = team_shot_div['id'].split('-')[-1]
            shot_divs = team_shot_div.find_all('div')
            print(team)
            rows = []
            for shot_div in shot_divs:
                style = shot_div['style']
                tip = shot_div['tip']
                _class = shot_div['class']

                top_value, left_value = self.__parse_syle(style)
                time_remaining, player_name, distance, points, score = self.__parse_tip(tip)
                period, player_reference, shot = self.__parse_class(_class)

                row = {
                    'Team': team,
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
                rows.append(row)

            data[team] = pd.DataFrame(rows)
        return data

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

class ShotChart(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/shot-chart/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = ShotChartResponse
        )

        self.get_request(**kwargs)
