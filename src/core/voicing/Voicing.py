from UnidentifiedVoicing import UnidentifiedVoicing


class Voicing(UnidentifiedVoicing):

    def __init__(self, root, chord, type, strings, tuning):
        super().__init__(tuning, strings)
        self._root = root
        self._chord = chord
        self._type = type

    def type(self):
        """ generated source for method getType """
        return self._type

    def root(self):
        """ generated source for method getRoot """
        return self._root

    def chord_type(self):
        """ generated source for method getChordType """
        return self.chord_type
