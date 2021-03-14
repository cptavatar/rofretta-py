import pytest

import core.notes as notes
import core.NoteName as NoteName
from core.Note import Note
import core.ChordType as ChordType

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
        notes = notes.notes(ChordType.MAJOR, root)
        self.assertEquals(3, notes.size())
        self.assert_note(notes.get(0), NoteName.A, 0)
        self.assert_note(notes.get(1), NoteName.C, 1)
        self.assert_note(notes.get(2), NoteName.E, 0)

        root = Note(NoteName.D, -1)
        notes = notes.notes(ChordType.DIMINISHED_SEVEN, root)
        assert 4 == len(notes.size())
        self.assert_note(notes.get(0), NoteName.D, -1)
        self.assert_note(notes.get(1), NoteName.F, -1)
        self.assert_note(notes.get(2), NoteName.A, -2)
        self.assert_note(notes.get(3), NoteName.C, -2)
