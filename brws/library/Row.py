from brws.library.utils import get_date, get_reference

class Row:
    def to_dict(self):
        data = {}
        for column in self.columns:
            name = column[0]
            query = column[1]

            if len(column) == 2:
                data[name] = self._get_text(query)
            elif type(column[2]) == str:
                attr = column[2]
                data[name] = self._get_attribute(query, attr)
            elif callable(column[2]):
                func = column[2]
                data[name] = self._apply_func(query, func)

        return data

    def _get_text(self, query):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            text = cells[0].text_content()
            if len(text) > 0:
                return text

        return None

    def _get_attribute(self, query, attr):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return cells[0].get(attr)

        return None

    def _apply_func(self, query, func):
        cells = self.html.xpath(query)

        #TODO check all updated endpoints, made a change that can break everything
        if len(cells) == 1:
            return func(cells[0])
        elif len(cells) > 1:
            return func(cells)

        return None

class ScheduleRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Date', "th[@data-stat='date_game']/a/@href", get_date),
            ('Start (ET)', "td[@data-stat='game_start_time']"),
            ('Visitor', "td[@data-stat='visitor_team_name']/a/@href", get_reference),
            ('Visitor PTS', "td[@data-stat='visitor_pts']"),
            ('Home', "td[@data-stat='home_team_name']/a/@href", get_reference),
            ('Home PTS', "td[@data-stat='home_pts']"),
            ('Game Reference', "td[@data-stat='box_score_text']/a/@href", get_reference),
            ('OT', "td[@data-stat='overtimes']"),
            ('Attendance', "td[@data-stat='attendance']"),
            ('Arena', "td[@data-stat='arena_name']"),
        ]

class LeadersRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            ('Type', "caption[@class='poptip']"),
            ('Player Name', "tr[@class='first_place']/td[@class='who']/a"),
            ('Player Name', "tr[@class='first_place']/td[@class='who']/a"),
            ('Player Reference', "tr[@class='first_place']/td[@class='who']/a/@href", lambda x : get_reference(x, 'player')),
            ('Value', "tr[@class='first_place']/td[@class='value']"),
        ]
