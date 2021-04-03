from core.Finger import Finger

DISABLED = -1


class InstrumentString():
    def __init__(self, fret=DISABLED, finger=Finger.UNKNOWN):
        self._fret = fret

        if isinstance(finger, int):
            self._finger = Finger.by_id(finger)
        else:
            self._finger = finger

    def fret(self):
        return self._fret

    def finger(self):
        return self._finger

    def is_disabled(self):
        return self._fret == DISABLED

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.finger == other.finger() and self._fret == other.fret()
        else:
            return False

    def __ne__(self, other):
        return not self.__eq__(other)
