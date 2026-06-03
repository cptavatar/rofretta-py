from enum import Enum


class Interval(Enum):
    PERFECT_UNISON = ("Unison", 0, "0", 0)
    MINOR_SECOND = ("Minor Second", 1, "\u266D2", 1)
    MAJOR_SECOND = ("Major second", 2, "2", 1)
    MINOR_THIRD = ("Minor Third", 3, "\u266D3", 2)
    MAJOR_THIRD = ("Major Third", 4, "3", 2)
    PERFECT_FOURTH = ("Perfect Fourth", 5, "4", 3)
    AUGMENTED_FOURTH = ("Augmented Fourth", 6, "\u266F4", 3)
    FLAT_FIFTH = ("Flat Fifth", 6, "\u266D5", 4)
    PERFECT_FIFTH = ("Perfect Fifth", 7, "5", 4)
    AUGMENTED_FIFTH = ("Augmented Fifth", 8, "\u266F5", 4)
    MINOR_SIXTH = ("Minor Sixth", 8, "\u266D6", 5)
    MAJOR_SIXTH = ("Major Sixth", 9, "6", 5)
    DIMINISHED_SEVENTH = ("Diminished Seventh", 9, "\u266D\u266D7", 6)
    MINOR_SEVENTH = ("Minor Seventh", 10, "\u266D7", 6)
    MAJOR_SEVENTH = ("Major Seventh", 11, "7", 6)
    OCTAVE = ("Octave", 12, "8", 7)
    MINOR_NINTH = ("Minor Ninth", 13, "\u266D9", 8)
    MAJOR_NINTH = ("Major Ninth", 14, "9", 8)
    AUGMENTED_NINTH = ("Augmented Ninth", 15, "\u266F9", 8)
    MINOR_TENTH = ("Minor Tenth", 15, "\u266D10", 9)
    MAJOR_TENTH = ("Major Tenth", 16, "10", 9)
    PERFECT_ELEVENTH = ("Perfect Eleventh", 17, "11", 10)
    AUGMENTED_ELEVENTH = ("Augmented Eleventh", 18, "\u266F11", 10)
    PERFECT_TWELFTH = ("Perfect Twelfth", 19, "12", 11)
    MINOR_THIRTEENTH = ("Minor Thirteenth", 20, "\u266D13", 12)
    MAJOR_THIRTEENTH = ("Major Thirteenth", 21, "13", 12)

    def __init__(self, name, offset, short_name, steps):
        self._friendly_name = name
        self._offset = offset
        self._short_name = short_name
        self._steps = steps

    def friendly_name(self):
        return self._friendly_name

    def offset(self):
        return self._offset

    def short_name(self):
        return self._short_name

    def steps(self):
        return self._steps

    @classmethod
    def by_size(cls, size):
        if size in intervals_by_size:
            return intervals_by_size[size]
        return None


intervals_by_size = {}

for interval in Interval:
    intervals_by_size[interval.offset()] = interval

intervals_by_size[9] = Interval.MAJOR_SIXTH
intervals_by_size[15] = Interval.MINOR_TENTH
