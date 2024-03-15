from brws.library.utils import get_date, get_reference

class Row:
    def to_dict(self):
        data = {}
        for column in self.columns:
            name = column[0]
            query = column[1]
            type_ = column[2]

            if type_ == 'text':
                data[name] = self._get_text(query)
            elif type_ == 'int':
                data[name] = self._get_int(query)
            elif type_ == 'get':
                attr = column[3]
                data[name] = self._get_attribute(query, attr)
            elif type_ == 'func':
                func = column[3]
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

        if len(cells) > 0:
            return func(cells[0])

    def _get_int(self, query):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return int(cells[0].text_content())

        return None

class ScheduleRow(Row):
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
