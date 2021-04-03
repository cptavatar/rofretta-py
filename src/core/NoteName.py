from enum import Enum


class NoteName(Enum):
    DISABLED = (-1, "", -1, 0)
    C = (0, "C", 0, 60)
    D = (2, "D", 1, 62)
    E = (4, "E", 2, 64)
    F = (5, "F", 3, 65)
    G = (7, "G", 4, 67)
    A = (9, "A", 5, 69)
    B = (11, "B", 6, 71)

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

    @classmethod
    def by_index(cls, index):
        return note_list[index]

    @classmethod
    def by_name(cls, name):
        if name in nn_by_name:
            return nn_by_name[name]
        return None

    @classmethod
    def by_offset(cls, offset):
        if offset in nn_by_offset:
            return nn_by_offset[offset]
        return None


note_list = [NoteName.C, NoteName.D, NoteName.E, NoteName.F, NoteName.G, NoteName.A, NoteName.B]
nn_by_name = {}
nn_by_offset = {}

for nn in NoteName:
    nn_by_name[nn.name()] = nn
    nn_by_offset[nn.offset()] = nn
