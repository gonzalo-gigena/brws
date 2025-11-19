from enum import Enum


class CustomEnum(Enum):
  def __new__(cls, real_value: str):
    obj = object.__new__(cls)
    obj._value_ = (real_value, len(cls.__members__))  # unique tuple
    obj._real_value = real_value
    return obj

  @property
  def real_value(self) -> str:
    return self._real_value

  def __str__(self) -> str:
    return self._real_value
