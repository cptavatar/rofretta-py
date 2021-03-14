class VoicingType:
    def __init__(self, name, is_movable):
        self._name = name
        self._is_movable = is_movable

    def valueOfPrettyName(cls, prettyName):
        """ generated source for method valueOfPrettyName """
        return cls.typeByPrettyName.get(prettyName)

    def is_movable(self):
        return self._is_movable

    def name(self):
        return self._name


OPEN = VoicingType("Open", False)
BAR = VoicingType("Bar", True)
MOVABLE_SHAPE = VoicingType("Shape", True)
