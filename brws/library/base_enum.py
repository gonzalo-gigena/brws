from enum import Enum


class CustomEnum(Enum):
    def __contains__(self, cls, item):
        try:
            cls(item)
        except ValueError:
            return False
        return True

    def __str__(self):
        return self.value
