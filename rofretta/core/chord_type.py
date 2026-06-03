from enum import Enum

from rofretta.core.interval import Interval


class ChordType(Enum):
    MAJOR = ("Major", "maj", [Interval.MAJOR_THIRD, Interval.PERFECT_FIFTH])
    MINOR = ("Minor", "min", [Interval.MINOR_THIRD, Interval.PERFECT_FIFTH])
    DOMINANT_SEVEN = (
        "Dominant Seven",
        "7",
        [Interval.MAJOR_THIRD, Interval.PERFECT_FIFTH, Interval.MINOR_SEVENTH],
    )
    SUSPENDED = ("Suspended", "sus", [Interval.PERFECT_FOURTH, Interval.PERFECT_FIFTH])
    MINOR_SEVEN = (
        "Minor Seven",
        "min7",
        [Interval.MINOR_THIRD, Interval.PERFECT_FIFTH, Interval.MINOR_SEVENTH],
    )
    MAJOR_FLAT_FIVE = (
        "Major Flat Five",
        "maj-5",
        [Interval.MAJOR_THIRD, Interval.FLAT_FIFTH],
    )
    AUGMENTED = ("Augmented", "+", [Interval.MAJOR_THIRD, Interval.AUGMENTED_FIFTH])
    MAJOR_SIX = (
        "Major Six",
        "6",
        [Interval.MAJOR_THIRD, Interval.PERFECT_FIFTH, Interval.MAJOR_SIXTH],
    )
    MAJOR_SIX_ADD_NINE = (
        "Major Six Add Nine",
        "6/9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SIXTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MINOR_SIX = (
        "Minor Six",
        "m6",
        [Interval.MINOR_THIRD, Interval.PERFECT_FIFTH, Interval.MAJOR_SIXTH],
    )
    MINOR_SIX_ADD_NINE = (
        "Minor Six Add Nine",
        "m6/9",
        [
            Interval.MINOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SIXTH,
            Interval.MAJOR_NINTH,
        ],
    )
    SEVEN_SUSPENDED = (
        "Seven Suspended",
        "sus7",
        [Interval.PERFECT_FOURTH, Interval.PERFECT_FIFTH, Interval.MINOR_SEVENTH],
    )
    MINOR_SEVEN_FLAT_FIVE = (
        "Minor Seven Flat Five",
        "min7-5",
        [Interval.MINOR_THIRD, Interval.FLAT_FIFTH, Interval.MINOR_SEVENTH],
    )
    DIMINISHED_SEVEN = (
        "Diminished Seven",
        "dim7",
        [Interval.MINOR_THIRD, Interval.FLAT_FIFTH, Interval.DIMINISHED_SEVENTH],
    )
    SEVEN_SHARP_FIVE = (
        "Seven Sharp Five",
        "7+5",
        [Interval.MAJOR_THIRD, Interval.AUGMENTED_FIFTH, Interval.MINOR_SEVENTH],
    )
    SEVEN_FLAT_FIVE = (
        "Seven Flat Five",
        "7-5",
        [Interval.MAJOR_THIRD, Interval.FLAT_FIFTH, Interval.MINOR_SEVENTH],
    )
    MAJOR_SEVEN = (
        "Major Seven",
        "maj7",
        [Interval.MAJOR_THIRD, Interval.PERFECT_FIFTH, Interval.MAJOR_SEVENTH],
    )
    MINOR_MAJOR_SEVEN = (
        "Minor Major Seven",
        "min+7",
        [Interval.MINOR_THIRD, Interval.PERFECT_FIFTH, Interval.MAJOR_SEVENTH],
    )
    MAJOR_ADD_NINE = (
        "Major Add Nine",
        "add9",
        [Interval.MAJOR_THIRD, Interval.PERFECT_FIFTH, Interval.MAJOR_NINTH],
    )
    SEVEN_SHARP_NINE = (
        "Seven Sharp Nine",
        "7+9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.AUGMENTED_NINTH,
        ],
    )
    SEVEN_FLAT_NINE = (
        "Seven Flat Nine",
        "7-9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MINOR_NINTH,
        ],
    )
    SEVEN_SHARP_FIVE_FLAT_NINE = (
        "Seven Sharp Five Flat Nine",
        "7+5-9",
        [
            Interval.MAJOR_THIRD,
            Interval.AUGMENTED_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MINOR_NINTH,
        ],
    )
    NINTH = (
        "Ninth",
        "9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MINOR_NINE = (
        "Minor Nine",
        "min9",
        [
            Interval.MINOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    NINE_SHARP_FIVE = (
        "Nine Sharp Five",
        "9+5",
        [
            Interval.MAJOR_THIRD,
            Interval.AUGMENTED_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    NINE_FLAT_FIVE = (
        "Nine Flat Five",
        "9-5",
        [
            Interval.MAJOR_THIRD,
            Interval.FLAT_FIFTH,
            Interval.MINOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MAJOR_NINE = (
        "Major Nine",
        "maj9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    NINE_SHARP_ELEVEN = (
        "Nine Sharp Eleven",
        "9+11",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MINOR_NINE_MAJOR_SEVEN = (
        "Minor Nine Major Seven",
        "min9+7",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    ELEVENTH = (
        "Eleventh",
        "11",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MINOR_ELEVEN = (
        "Minor Eleven",
        "min11",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    THIRTEENTH = (
        "Thirteenth",
        "13",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    THIRTEENTH_FLAT_NINE = (
        "Thirteenth Flat Nine",
        "13-9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    THIRTEENTH_FLAT_FIVE_FLAT_NINE = (
        "Thirteenth Flat Five Flat Nine",
        "13-5-9",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )
    MINOR_THIRTEENTH = (
        "Minor Thirteenth",
        "min13",
        [
            Interval.MAJOR_THIRD,
            Interval.PERFECT_FIFTH,
            Interval.MAJOR_SEVENTH,
            Interval.MAJOR_NINTH,
        ],
    )

    def __init__(self, name, short_name, intervals):
        self._friendly_name = name
        self._short_name = short_name
        self._intervals = intervals

    def friendly_name(self):
        return self._friendly_name

    def short_name(self):
        return self._short_name

    def intervals(self):
        return self._intervals

    @classmethod
    def by_name(cls, friendly_name):
        if friendly_name in CT_BY_NAME:
            return CT_BY_NAME[friendly_name]
        return None

    @classmethod
    def by_short_name(cls, short_name):
        if short_name in CT_BY_SHORT_NAME:
            return CT_BY_SHORT_NAME[short_name]
        return None

    @classmethod
    def by_size(cls, size):
        if size in CT_BY_SIZE:
            return CT_BY_SIZE[size]
        return None


CT_BY_NAME = {}
CT_BY_SHORT_NAME = {}
CT_BY_SIZE = {}

for ct in ChordType:
    CT_BY_NAME[ct.friendly_name()] = ct
    CT_BY_SHORT_NAME[ct.short_name()] = ct
    size = len(ct.intervals()) + 1
    if size not in CT_BY_SIZE:
        CT_BY_SIZE[size] = []
    CT_BY_SIZE[size].append(ct)
