
import

import static org.junit.Assert.assertEquals;

public class AssertCore {
    public static void assertNote(Note note, NoteName name, int modifier) {
        assertEquals(name, note.getRoot());
        assertEquals(modifier, note.getModifier());
    }

    public static void assertNoteNames(List<Note> notes, List<String> names) {
        assertEquals(notes.size(), names.size());
        for (int i = 0; i < notes.size(); i++) {
            assertEquals(notes.get(i).toString(), names.get(i));
        }
    }
}
