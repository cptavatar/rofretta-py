class Note:
    def __init__(self, note, modifier):
        self._modifier = modifier
        self._root = note
        self._offset = modifier + self._root.offset()

    def root(self):
        return self._root

    def modifier(self):
        return self._modifier

    def is_disabled(self):
        return self._root.is_disabled()

    def offset(self):
        return self._offset

    def enharmonic_value(self):
        if self.is_disabled():
            return -1
        calculated_value = self._root.offset() + self.modifier()
        if calculated_value < 0:
            calculated_value = 12 + calculated_value
        elif calculated_value > 11:
            calculated_value = calculated_value - 12
        return calculated_value

    def __str__(self):
        if self.is_disabled():
            return "X"

        retval = self._root.name()
        modifier = self._modifier
        while modifier > 0:
            retval = retval + "#"
            modifier -= 1
        while modifier < 0:
            retval = retval + "b"
            modifier += 1
        return retval

    def __hash__(self):
        return hash(str(self))

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return (
                self._root == other.root()
                and self._modifier == other.modifier()
                and self._offset == other.offset()
            )
        return False

    def __ne__(self, other):
        return not self.__eq__(other)
