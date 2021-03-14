package net.alexrose.rofretta.detection;

import net.alexrose.rofretta.core.Chord;
import net.alexrose.rofretta.core.ChordType;
import net.alexrose.rofretta.core.note.Note;
import net.alexrose.rofretta.core.note.NoteName;
import net.alexrose.rofretta.core.voicing.Voicing;
import net.alexrose.rofretta.detection.relationship.IntervalSignatureBuilder;
import net.alexrose.rofretta.detection.relationship.NoteRelationshipDetectionAlgorithm;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.junit.runners.Parameterized;

import java.util.*;

import static net.alexrose.rofretta.core.AssertCore.assertNote;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

/**
 * Created by alex on 10/11/16.
 */
@RunWith(Parameterized.class)
public class VoicingDetectorTest {
    private static List<TestVoicing> simpleTests = new ArrayList<>();
    private static Map<String, List<Chord>> enharmonicTests = new HashMap<>();

    static {
        simpleTests.add(new TestVoicing("x00232", ChordType.MAJOR, NoteName.D, 0));
        simpleTests.add(new TestVoicing("133211", ChordType.MAJOR, NoteName.F, 0));
        simpleTests.add(new TestVoicing("002230", ChordType.SUSPENDED, NoteName.A, 0));
        simpleTests.add(new TestVoicing("x1233x", ChordType.MAJOR_FLAT_FIVE, NoteName.A, 1));
        simpleTests.add(new TestVoicing("x221x2", ChordType.MAJOR_ADD_NINE, NoteName.E, 0));
        simpleTests.add(new TestVoicing("xx5333", ChordType.MINOR, NoteName.G, 0));
        simpleTests.add(new TestVoicing("x00011", ChordType.MAJOR_SIX_ADD_NINE, NoteName.F, 0));
        simpleTests.add(new TestVoicing("034200", ChordType.MINOR_SIX_ADD_NINE, NoteName.A, 0));
        simpleTests.add(new TestVoicing("002020", ChordType.DOMINANT_SEVEN, NoteName.A, 0));
        /*
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0));
        voicings.add(new TestVoicing("x00232",ChordType.MAJOR,NoteName.D,0)); */

        List<Chord> chords = new ArrayList<>();
        chords.add(new Chord(ChordType.AUGMENTED, new Note(NoteName.C, 0)));
        chords.add(new Chord(ChordType.AUGMENTED, new Note(NoteName.E, 0)));
        chords.add(new Chord(ChordType.AUGMENTED, new Note(NoteName.G, 1)));
        enharmonicTests.put("xx2110", chords);

        chords = new ArrayList<>();
        chords.add(new Chord(ChordType.MINOR_SIX, new Note(NoteName.D, 0)));
        enharmonicTests.put("x00201", chords);

        chords = new ArrayList<>();
        chords.add(new Chord(ChordType.MAJOR_SIX, new Note(NoteName.D, 0)));
        enharmonicTests.put("x00202", chords);
    }

    private VoicingDetector detector;

    public VoicingDetectorTest(VoicingDetector detector) {
        this.detector = detector;
    }

    @Parameterized.Parameters
    public static Collection<VoicingDetector> detectors() {
        return Arrays.asList(new VoicingDetector[]{
                new VoicingDetector(new NoteRelationshipDetectionAlgorithm(IntervalSignatureBuilder.allIntervals())),
                new VoicingDetector(),
                new VoicingDetector(new NoteRelationshipDetectionAlgorithm(IntervalSignatureBuilder.allIntervals())),
                new VoicingDetector()
        });
    }

    @Test
    public void testDetector() throws Exception {
        Date now = new Date();

        for (TestVoicing input : simpleTests) {
            testChord(detector, input);
        }
        Date end = new Date();
        System.out.println(detector.toString() + " took " + (end.getTime() - now.getTime()) + "ms");
    }

    private void testChord(VoicingDetector detector, TestVoicing input) {
        Optional<List<Voicing>> retval = detector.detect(input.getVoicing());
        assertTrue(retval.isPresent());
        List<Voicing> list = retval.get();
        assertEquals(input.voicing + " " + input.type.getPrettyName() + " should have one match", 1, list.size());
        Voicing voicing = list.get(0);
        assertEquals(input.getType(), voicing.getChordType());
        assertNote(voicing.getRoot(), input.getRoot(), input.getOffset());
    }

    static class TestVoicing {
        private String voicing;
        private ChordType type;
        private NoteName root;
        private int offset;

        TestVoicing(String voicing, ChordType type, NoteName root, int offset) {
            this.voicing = voicing;
            this.type = type;
            this.root = root;
            this.offset = offset;
        }

        public String getVoicing() {
            return voicing;
        }

        public ChordType getType() {
            return type;
        }

        public NoteName getRoot() {
            return root;
        }

        public int getOffset() {
            return offset;
        }
    }
}
