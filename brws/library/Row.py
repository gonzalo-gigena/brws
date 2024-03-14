class Row:
    def to_dict(self):
        data = {}
        for column in self.columns:
            name = column[0]
            query = column[1]
            type_ = column[2]
            
            if type_ == 'text':
                data[name] = self.__get_text(query)
            elif type_ == 'get':
                attr = column[3]
                data[name] = self.__get_attribute(query, attr)
        return data
    
    def __get_text(self, query):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return cells[0].text_content()

        return None
    
    def __get_attribute(self, query, attr):
        cells = self.html.xpath(query)

        if len(cells) > 0:
            return cells[0].get(attr)

        return None
