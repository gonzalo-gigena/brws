from brws.library.Row import Row
#TODO
class PerGameRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [

        ]

class TotalRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [

        ]

class PerPossRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [

        ]

class AdvancedRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            
        ]

class ShootingRow(Row):
    def __init__(self, html):
        self.html = html

    @property
    def columns(self):
        return [
            
        ]
