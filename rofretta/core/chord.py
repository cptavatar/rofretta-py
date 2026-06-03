class Chord:
    def __init__(self, chord_type, root):
        self._chord_type = chord_type
        self._root = root

    def root(self):
        return self._root

    def type(self):
        return self._chord_type
