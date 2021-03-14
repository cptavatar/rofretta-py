package net.alexrose.rofretta.core.scale;

import net.alexrose.rofretta.core.note.Note;
import net.alexrose.rofretta.core.note.NoteFactory;
import org.junit.Test;

import java.util.Arrays;
import java.util.List;

import static net.alexrose.rofretta.core.AssertCore.assertNoteNames;

public class ScaleFactoryTest {

    @Test
    public void notesForScale() throws Exception {
        List<Note> notes = ScaleFactory.notesForScale(NoteFactory.note("C"), ScaleType.MAJOR);
        assertNoteNames(notes, Arrays.asList("C", "D", "E", "F", "G", "A", "B"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("D"), ScaleType.DORIAN);
        assertNoteNames(notes, Arrays.asList("D", "E", "F", "G", "A", "B", "C"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("E"), ScaleType.PHRYGIAN);
        assertNoteNames(notes, Arrays.asList("E", "F", "G", "A", "B", "C", "D"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("F"), ScaleType.LYDIAN);
        assertNoteNames(notes, Arrays.asList("F", "G", "A", "B", "C", "D", "E"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("G"), ScaleType.MIXOLYDIAN);
        assertNoteNames(notes, Arrays.asList("G", "A", "B", "C", "D", "E", "F"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("A"), ScaleType.MINOR);
        assertNoteNames(notes, Arrays.asList("A", "B", "C", "D", "E", "F", "G"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("B"), ScaleType.LOCRIAN);
        assertNoteNames(notes, Arrays.asList("B", "C", "D", "E", "F", "G", "A"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("A"), ScaleType.HARMONIC_MINOR);
        assertNoteNames(notes, Arrays.asList("A", "B", "C", "D", "E", "F", "G#"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("C"), ScaleType.MAJOR_PENATONIC);
        assertNoteNames(notes, Arrays.asList("C", "D", "E", "G", "A"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("A"), ScaleType.MINOR_PENATONIC);
        assertNoteNames(notes, Arrays.asList("A", "C", "D", "E", "G"));
        notes = ScaleFactory.notesForScale(NoteFactory.note("A"), ScaleType.BLUES);
        assertNoteNames(notes, Arrays.asList("A", "C", "D", "D#", "E", "G"));
    }
}