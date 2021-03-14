package net.alexrose.rofretta.core.note;

import net.alexrose.rofretta.core.Interval;
import org.junit.Test;

import static org.junit.Assert.assertEquals;

public class NoteServiceTest {


    @Test
    public void intervalBetween() throws Exception {
        Note start = new Note(NoteName.A, 0);
        Note end = new Note(NoteName.E, 0);
        assertEquals(Interval.PERFECT_FIFTH, NoteService.intervalBetween(start, end));

        start = new Note(NoteName.E, 0);
        end = new Note(NoteName.G, 1);
        assertEquals(Interval.MAJOR_THIRD, NoteService.intervalBetween(start, end));
    }


}