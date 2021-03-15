import core.Interval as Interval


class BasicChordSignature():
    def __init__(self, type):
        self._type = type
        self._intervals = []
        for interval in type.intervals:
            if interval.offset() > 12:
                self._intervals.append(Interval.by_int(interval.offset() - 12))
            else:
                self._intervals.append(interval)

    def signature(self):
        return self._intervals

    def match(self):
        return self._type
