from rofretta.core.unidentified_voicing import UnidentifiedVoicing


class Voicing(UnidentifiedVoicing):
    def __init__(self, root, chord_type, voicing_type, strings, tuning):
        super().__init__(strings, tuning)
        self._root = root
        self._chord_type = chord_type
        self._type = voicing_type

    def type(self):
        return self._type

    def root(self):
        return self._root

    def chord_type(self):
        return self._chord_type
