from core.UnidentifiedVoicing import UnidentifiedVoicing

class Voicing(UnidentifiedVoicing):

    def __init__(self, root, chord, type, strings, tuning):
        super().__init__(tuning, strings)
        self._root = root
        self._chord = chord
        self._type = type

    def type(self):
        return self._type

    def root(self):
        return self._root

    def chord_type(self):
        return self.chord_type
