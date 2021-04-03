from enum import Enum


class VoicingType(Enum):
    OPEN = ("Open", False)
    BAR = ("Bar", True)
    MOVABLE_SHAPE = ("Shape", True)

    def __init__(self, name, is_movable):
        self._name = name
        self._is_movable = is_movable

    def is_movable(self):
        return self._is_movable

    def name(self):
        return self._name
