from enum import Enum


class NoteName(Enum):
    """
    Enumeration for the basic note names (A-C) as well as a placeholder
    that can be used as a type-safe way to communicate a note is disabled

    We store 3 values
    - where the note is along a scale, for chromatic math
    - a string, so we can print out our name
    - where the note is in a list of just names, for diatonic math.
    """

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
        return ALL_NOTE_NAMES[index]

    @classmethod
    def by_name(cls, name):
        if name in NN_BY_NAME:
            return NN_BY_NAME[name]
        return None

    @classmethod
    def by_offset(cls, offset):
        if offset in nn_by_offset:
            return nn_by_offset[offset]
        return None


ALL_NOTE_NAMES = (
    NoteName.C,
    NoteName.D,
    NoteName.E,
    NoteName.F,
    NoteName.G,
    NoteName.A,
    NoteName.B,
)
NN_BY_NAME = {}
nn_by_offset = {}

for nn in NoteName:
    NN_BY_NAME[nn.name()] = nn
    nn_by_offset[nn.offset()] = nn
