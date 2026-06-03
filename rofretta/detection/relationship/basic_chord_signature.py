from rofretta.core.interval import Interval


class BasicChordSignature:
    def __init__(self, chord_type):
        self._type = chord_type
        self._intervals = []
        for interval in chord_type.intervals():
            if interval.offset() > 12:
                self._intervals.append(Interval.by_size(interval.offset() - 12))
            else:
                self._intervals.append(interval)

    def signature(self):
        return self._intervals

    def match(self):
        return self._type
