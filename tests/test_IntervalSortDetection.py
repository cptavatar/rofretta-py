from detection.VoicingDetector import VoicingDetector
from detection.relationship.NoteRelationshipDetectionAlgorithm import NoteRelationshipDetectionAlgorithm
import detection.relationship.IntervalSigatureBuilder as IntervalSignatureBuilder
import core.ChordType as ChordType
import core.NoteName as NoteName
from BaseTest import BaseTest


class IntervalSortDetectionTest(BaseTest):

    def detectSimpleOpen(self):
        detector = VoicingDetector(NoteRelationshipDetectionAlgorithm(IntervalSignatureBuilder.allIntervals()))

        retval = detector.detect("x00232")
        assert 1 == len(retval)
        voicing = retval[0]
        assert ChordType.MAJOR == voicing.getChordType()
        self.assert_note(voicing.getRoot(), NoteName.D, 0)

        retval = detector.detect("032010")
        assert 1, len(retval)
        voicing = retval[0]
        assert ChordType.MAJOR == voicing.chord_type()
        self.assert_note(voicing.getRoot(), NoteName.C, 0)
