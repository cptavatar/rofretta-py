from core.Interval import *


class ChordType():

    def __init__(self, name, short_name, intervals):
        self._name = name
        self._short_name = short_name
        self._intervals = intervals

    def name(self):
        return self._name

    def short_name(self):
        return self._short_name

    def intervals(self):
        return self._intervals


MAJOR = ChordType("Major", "maj", [MAJOR_THIRD, PERFECT_FIFTH])
MINOR = ChordType("Minor", "min", [MINOR_THIRD, PERFECT_FIFTH])
DOMINANT_SEVEN = ChordType("Dominant Seven", "7", [MAJOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH])
SUSPENDED = ChordType("Suspended", "sus", [PERFECT_FOURTH, PERFECT_FIFTH])
MINOR_SEVEN = ChordType("Minor Seven", "min7", [MINOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH])
MAJOR_FLAT_FIVE = ChordType("Major Flat Five", "maj-5", [MAJOR_THIRD, FLAT_FIFTH])
AUGMENTED = ChordType("Augmented", "+", [MAJOR_THIRD, AUGMENTED_FIFTH])
MAJOR_SIX = ChordType("Major Six", "6", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SIXTH])
MAJOR_SIX_ADD_NINE = ChordType("Major Six Add Nine", "6/9", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SIXTH, MAJOR_NINTH])
MINOR_SIX = ChordType("Minor Six", "m6", [MINOR_THIRD, PERFECT_FIFTH, MAJOR_SIXTH])
MINOR_SIX_ADD_NINE = ChordType("Minor Six Add Nine", "m6/9", [MINOR_THIRD, PERFECT_FIFTH, MAJOR_SIXTH, MAJOR_NINTH])
SEVEN_SUSPENDED = ChordType("Seven Suspended", "sus7", [PERFECT_FOURTH, PERFECT_FIFTH, MINOR_SEVENTH])
MINOR_SEVEN_FLAT_FIVE = ChordType("Minor Seven Flat Five", "min7-5", [MINOR_THIRD, FLAT_FIFTH, MINOR_SEVENTH])
DIMINISHED_SEVEN = ChordType("Diminished Seven", "dim7", [MINOR_THIRD, FLAT_FIFTH, DIMINISHED_SEVENTH])
SEVEN_SHARP_FIVE = ChordType("Seven Sharp Five", "7+5", [MAJOR_THIRD, AUGMENTED_FIFTH, MINOR_SEVENTH])
SEVEN_FLAT_FIVE = ChordType("Seven Flat Five", "7-5", [MAJOR_THIRD, FLAT_FIFTH, MINOR_SEVENTH])
MAJOR_SEVEN = ChordType("Major Seven", "maj7", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH])
MINOR_MAJOR_SEVEN = ChordType("Minor Major Seven", "min+7", [MINOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH])
MAJOR_ADD_NINE = ChordType("Major Add Nine", "add9", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_NINTH])
SEVEN_SHARP_NINE = ChordType("Seven Sharp Nine", "7+9", [MAJOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH, AUGMENTED_NINTH])
SEVEN_FLAT_NINE = ChordType("Seven Flat Nine", "7-9", [MAJOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH, MINOR_NINTH])
SEVEN_SHARP_FIVE_FLAT_NINE = ChordType("Seven Sharp Five Flat Nine", "7+5-9",
                                       [MAJOR_THIRD, AUGMENTED_FIFTH, MINOR_SEVENTH, MINOR_NINTH])
NINTH = ChordType("Ninth", "9", [MAJOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH, MAJOR_NINTH])
MINOR_NINE = ChordType("Minor Nine", "min9", [MINOR_THIRD, PERFECT_FIFTH, MINOR_SEVENTH, MAJOR_NINTH])
NINE_SHARP_FIVE = ChordType("Nine Sharp Five", "9+5", [MAJOR_THIRD, AUGMENTED_FIFTH, MINOR_SEVENTH, MAJOR_NINTH])
NINE_FLAT_FIVE = ChordType("Nine Flat Five", "9-5", [MAJOR_THIRD, FLAT_FIFTH, MINOR_SEVENTH, MAJOR_NINTH])
MAJOR_NINE = ChordType("Major Nine", "maj9", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
NINE_SHARP_ELEVEN = ChordType("Nine Sharp Eleven", "9+11", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
MINOR_NINE_MAJOR_SEVEN = ChordType("Minor Nine Major Seven", "min9+7",
                                   [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
ELEVENTH = ChordType("Eleventh", "11", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
MINOR_ELEVEN = ChordType("Minor Eleven", "min11", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
THIRTEENTH = ChordType("Thirteenth", "13", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
THIRTEENTH_FLAT_NINE = ChordType("Thirteenth Flat Nine", "13-9",
                                 [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
THIRTEENTH_FLAT_FIVE_FLAT_NINE = ChordType("Thirteenth Flat Five Flat Nine", "13-5-9",
                                           [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])
MINOR_THIRTEENTH = ChordType("Minor Thirteenth", "min13", [MAJOR_THIRD, PERFECT_FIFTH, MAJOR_SEVENTH, MAJOR_NINTH])

chord_types = [
    MAJOR, MINOR, DOMINANT_SEVEN, SUSPENDED, MINOR_SEVEN, MAJOR_FLAT_FIVE, AUGMENTED, MAJOR_SIX,
    MAJOR_SIX_ADD_NINE, MINOR_SIX, MINOR_SIX_ADD_NINE, SEVEN_SUSPENDED, MINOR_SEVEN_FLAT_FIVE,
    DIMINISHED_SEVEN, SEVEN_SHARP_FIVE, SEVEN_FLAT_FIVE, MAJOR_SEVEN, MINOR_MAJOR_SEVEN, MAJOR_ADD_NINE,
    SEVEN_SHARP_NINE, SEVEN_FLAT_NINE, SEVEN_SHARP_FIVE_FLAT_NINE, NINTH, MINOR_NINE, NINE_SHARP_FIVE,
    NINE_FLAT_FIVE, MAJOR_NINE, NINE_SHARP_ELEVEN, MINOR_NINE_MAJOR_SEVEN, ELEVENTH, MINOR_ELEVEN,
    THIRTEENTH, THIRTEENTH_FLAT_NINE, THIRTEENTH_FLAT_FIVE_FLAT_NINE, MINOR_THIRTEENTH]

types_by_name = {}
types_by_short_name = {}
types_by_size = {}

for type in chord_types:
    types_by_name[type.name()] = type
    types_by_short_name[type.short_name()] = type
    size = len(type.intervals())
    if size not in types_by_size:
        types_by_size[size] = []
    types_by_size[size].append(type)
