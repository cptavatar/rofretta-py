import rofretta.core.notes as notes
import test_base
from rofretta.core.chord_type import ChordType
from rofretta.core.interval import Interval
from rofretta.core.note import Note
from rofretta.core.note_name import NoteName


def test_note_by_string():
    note = notes.note("Bb")
    assert note == Note(NoteName.B, -1)


def test_note_by_number():
    note = notes.note(60)
    test_base.assert_note(note, NoteName.C, 0)
    note = notes.note(63)
    test_base.assert_note(note, NoteName.D, 1)


def test_notes():
    root = Note(NoteName.A, 0)
    results = notes.notes(ChordType.MAJOR, root)
    assert 3 == len(results)
    test_base.assert_note(results[0], NoteName.A, 0)
    test_base.assert_note(results[1], NoteName.C, 1)
    test_base.assert_note(results[2], NoteName.E, 0)

    root = Note(NoteName.D, -1)
    results = notes.notes(ChordType.DIMINISHED_SEVEN, root)
    assert 4 == len(results)
    test_base.assert_note(results[0], NoteName.D, -1)
    test_base.assert_note(results[1], NoteName.F, -1)
    test_base.assert_note(results[2], NoteName.A, -2)
    test_base.assert_note(results[3], NoteName.C, -2)


def test_interval_between():
    start = Note(NoteName.A, 0)
    end = Note(NoteName.E, 0)
    assert Interval.PERFECT_FIFTH == notes.interval_between(start, end)

    start = Note(NoteName.E, 0)
    end = Note(NoteName.G, 1)
    assert Interval.MAJOR_THIRD, notes.interval_between(start, end)
