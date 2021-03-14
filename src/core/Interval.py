class Interval():

    def __init__(self, name, offset, short_name, steps):
        self._name = name
        self._offset = offset
        self._short_name = short_name
        self._steps = steps

    def name(self):
        return self._name

    def offset(self):
        return self._offset

    def short_name(self):
        return self._short_name

    def steps(self):
        return self._steps


PERFECT_UNISON = Interval("Unison", 0, "0", 0)
MINOR_SECOND = Interval("Minor Second", 1, "\u266D2", 1)
MAJOR_SECOND = Interval("Major second", 2, "2", 1)
MINOR_THIRD = Interval("Minor Third", 3, "\u266D3", 2)
MAJOR_THIRD = Interval("Major Third", 4, "3", 2)
PERFECT_FOURTH = Interval("Perfect Fourth", 5, "4", 3)
AUGMENTED_FOURTH = Interval("Augmented Fourth", 6, "\u266F4", 3)
FLAT_FIFTH = Interval("Flat Fifth", 6, "\u266D5", 4)
PERFECT_FIFTH = Interval("Perfect Fifth", 7, "5", 4)
AUGMENTED_FIFTH = Interval("Augmented Fifth", 8, "\u266F5", 4)
MINOR_SIXTH = Interval("Minor Sixth", 8, "\u266D6", 5)
MAJOR_SIXTH = Interval("Major Sixth", 9, "6", 5)
DIMINISHED_SEVENTH = Interval("Diminished Seventh", 9, "\u266D\u266D7", 6)
MINOR_SEVENTH = Interval("Minor Seventh", 10, "\u266D7", 6)
MAJOR_SEVENTH = Interval("Major Seventh", 11, "7", 6)
OCTAVE = Interval("Octave", 12, "8", 7)
MINOR_NINTH = Interval("Minor Ninth", 13, "\u266D9", 8)
MAJOR_NINTH = Interval("Major Ninth", 14, "9", 8)
AUGMENTED_NINTH = Interval("Augmented Ninth", 15, "\u266F9", 8)
MINOR_TENTH = Interval("Minor Tenth", 15, "\u266D10", 9)
MAJOR_TENTH = Interval("Major Tenth", 16, "10", 9)
PERFECT_ELEVENTH = Interval("Perfect Eleventh", 17, "11", 10)
AUGMENTED_ELEVENTH = Interval("Augmented Eleventh", 18, "\u266F11", 10)
PERFECT_TWELFTH = Interval("Perfect Twelfth", 19, "12", 11)
MINOR_THIRTEENTH = Interval("Minor Thirteenth", 20, "\u266D13", 12)
MAJOR_THIRTHEENTH = Interval("Major Thirteenth", 21, "13", 12)

intervals = [
    PERFECT_UNISON, MINOR_SECOND, MAJOR_SECOND, MINOR_THIRD, MAJOR_THIRD, PERFECT_FOURTH,
    AUGMENTED_FOURTH, FLAT_FIFTH, PERFECT_FIFTH, AUGMENTED_FIFTH, MINOR_SIXTH, MAJOR_SIXTH,
    DIMINISHED_SEVENTH, MINOR_SEVENTH, MAJOR_SEVENTH, OCTAVE, MINOR_NINTH, MAJOR_NINTH,
    AUGMENTED_NINTH, MINOR_TENTH, MAJOR_TENTH, PERFECT_ELEVENTH, AUGMENTED_ELEVENTH,
    PERFECT_TWELFTH, MINOR_THIRTEENTH, MAJOR_THIRTHEENTH]

intervals_by_size = {}

for interval in intervals:
    intervals_by_size[interval.offset()] = interval

intervals_by_size[9] = MAJOR_SIXTH
intervals_by_size[15] = MINOR_TENTH
