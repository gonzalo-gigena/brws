import lxml.html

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
