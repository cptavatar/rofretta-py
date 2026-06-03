class NoteRelationship:
    def __init__(self, note):
        self._note = note
        self._intervals = {}

    def add(self, interval, relationship):
        self._intervals[interval] = relationship

    def note(self):
        return self._note

    def related_note(self, interval):
        if interval in self._intervals:
            return self._intervals[interval]
        return None

    def contains(self, interval):
        return interval in self._intervals

    def intervals(self):
        return self._intervals.keys()

    def contains_all(self, signature):
        for element in signature:
            if element not in self._intervals:
                return False
        return True
