class Instrument(object):
    def __init__(self, name, tunings, max_fret):
        self._name = name
        self._tunings = tunings
        self._max_fret = max_fret

    def name(self):
        return self._name

    def tunings(self):
        return self._tunings

    def num_strings(self):
        return len(self._tunings)

    def max_fret(self):
        return self._max_fret


GUITAR_STANDARD = Instrument("Guitar, Standard Tuning", [40, 45, 50, 55, 59, 64], 24)
