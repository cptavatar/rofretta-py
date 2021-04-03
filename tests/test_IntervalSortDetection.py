import detection.relationship.IntervalSigatureBuilder as IntervalSignatureBuilder
import test_base
from core.ChordType import ChordType
from core.NoteName import NoteName
from detection.VoicingDetector import VoicingDetector
from detection.relationship.NoteRelationshipDetectionAlgorithm import NoteRelationshipDetectionAlgorithm


def test_interval_sort_detector_simple():
    detector = VoicingDetector(NoteRelationshipDetectionAlgorithm(IntervalSignatureBuilder.all_intervals()))

    retval = detector.detect("x00232")
    assert 1 == len(retval)
    voicing = retval[0]
    assert ChordType.MAJOR == voicing.chord_type()
    test_base.assert_note(voicing.root(), NoteName.D, 0)

    retval = detector.detect("032010")
    assert 1, len(retval)
    voicing = retval[0]
    assert ChordType.MAJOR == voicing.chord_type()
    test_base.assert_note(voicing.root(), NoteName.C, 0)
