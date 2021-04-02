import pytest
from detection.VoicingDetector import VoicingDetector
import core.ChordType as ChordType
import core.NoteName as NoteName
from BaseTest import BaseTest


class TestVocingDetector(BaseTest):

    @pytest.mark.parametrize("voicing,type, root,offset", [
        ("x00232", ChordType.MAJOR, NoteName.D, 0),
        ("133211", ChordType.MAJOR, NoteName.F, 0),
        ("002230", ChordType.SUSPENDED, NoteName.A, 0),
        ("x1233x", ChordType.MAJOR_FLAT_FIVE, NoteName.A, 1),
        ("x221x2", ChordType.MAJOR_ADD_NINE, NoteName.E, 0),
        ("xx5333", ChordType.MINOR, NoteName.G, 0),
        ("x00011", ChordType.MAJOR_SIX_ADD_NINE, NoteName.F, 0),
        ("034200", ChordType.MINOR_SIX_ADD_NINE, NoteName.A, 0),
        ("002020", ChordType.DOMINANT_SEVEN, NoteName.A, 0)])
    def test_simple(self, voicing, type, root, offset):
        detector = VoicingDetector()
        results = detector.detect(voicing)
        assert len(results) == 1
        voicing = results[0]
        assert voicing.chord_type() == type
        self.assert_note(voicing.root(), root, offset)
