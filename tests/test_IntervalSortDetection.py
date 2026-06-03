import rofretta.detection.relationship.interval_signature_builder as IntervalSignatureBuilder
import test_base
from rofretta.core.chord_type import ChordType
from rofretta.core.note_name import NoteName
from rofretta.detection.voicing_detector import VoicingDetector
from rofretta.detection.relationship.note_relationship_detector import NoteRelationshipDetectionAlgorithm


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
