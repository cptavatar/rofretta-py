class NoteName:
    def __init__(self, offset, name, index, default):
        self._offset = offset
        self._name = name
        self._index = index
        self._default = default

    def offset(self):
        return self._offset

    def name(self):
        return self._name

    def index(self):
        return self._index

    def default(self):
        return self._default

    def is_disabled(self):
        return self._offset == -1


DISABLED = NoteName(-1, "", -1, 0)
C = NoteName(0, "C", 0, 60)
D = NoteName(2, "D", 1, 62)
E = NoteName(4, "E", 2, 64)
F = NoteName(5, "F", 3, 65)
G = NoteName(7, "G", 4, 67)
A = NoteName(9, "A", 5, 69)
B = NoteName(11, "B", 6, 71)

notes = [C, D, E, F, G, A, B]
by_name = {}
by_offset = {}

for note in notes:
    by_name[note.name()] = note
    by_offset[note.offset()] = note
