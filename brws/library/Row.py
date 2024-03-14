from brws.library.utils import get_reference


class Row:
    def to_dict(self):
        data = {}
        for column in self.columns:
            name = column[0]
            query = column[1]
            type_ = column[2]

            if type_ == 'text':
                data[name] = self._get_text(query)
            elif type_ == 'get':
                attr = column[3]
                data[name] = self._get_attribute(query, attr)
            elif type_ == 'href':
                reference_type = column[3]
                data[name] = self._get_href(query, reference_type)

        return data

    def _get_text(self, query):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return cells[0].text_content()

        return None

    def _get_attribute(self, query, attr):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return cells[0].get(attr)

        return None

    def _get_href(self, query, reference_type):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return get_reference(cells[0], reference_type)
