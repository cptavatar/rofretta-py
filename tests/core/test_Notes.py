import core.notes as notes
import core.NoteName as NoteName
from core.Note import Note
import core.ChordType as ChordType
import core.Interval as Interval

from BaseTest import BaseTest


class TestNotes(BaseTest):

    def test_note_by_string(self):
        note = notes.note("Bb")
        assert note == Note(NoteName.B, -1)

    def test_note_by_number(self):
        note = notes.note(60)
        self.assert_note(note, NoteName.C, 0)
        note = notes.note(63)
        self.assert_note(note, NoteName.D, 1)

    def test_notes(self):
        root = Note(NoteName.A, 0)
        results = notes.notes(ChordType.MAJOR, root)
        assert 3 == len(results)
        self.assert_note(results[0],NoteName.A, 0)
        self.assert_note(results[1], NoteName.C, 1)
        self.assert_note(results[2], NoteName.E, 0)

        root = Note(NoteName.D, -1)
        results = notes.notes(ChordType.DIMINISHED_SEVEN, root)
        assert 4 == len(results)
        self.assert_note(results[0], NoteName.D, -1)
        self.assert_note(results[1], NoteName.F, -1)
        self.assert_note(results[2], NoteName.A, -2)
        self.assert_note(results[3], NoteName.C, -2)

    def test_interval_between(self):
        start = Note(NoteName.A, 0)
        end = Note(NoteName.E, 0)
        assert Interval.PERFECT_FIFTH == notes.interval_between(start, end)

        start = Note(NoteName.E, 0)
        end = Note(NoteName.G, 1)
        assert Interval.MAJOR_THIRD, notes.interval_between(start, end)

