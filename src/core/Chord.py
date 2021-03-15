
class Chord:
    def __init__(self, type, root):
        self._type = type
        self._root = root

    def root(self):
        return self._root

    def type(self):
        return self._type
