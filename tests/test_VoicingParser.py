import parsing.VoicingParser as VoicingParser
import core.NoteName as NoteName
import core.ChordType as ChordType
import core.Instrument as Instrument
from BaseTest import BaseTest

class TestVoicingParser(BaseTest):
    def test_parse(self):
        voicing = VoicingParser.parse("032010 x32x1x C maj", Instrument.GUITAR_STANDARD);

        assert voicing is not None

        assert ChordType.MAJOR == voicing.chord_type()
        self.assert_note(voicing.root(), NoteName.C, 0)

        strings = voicing.strings()
        assert 0 == strings[0].fret()
        assert "" == strings[0].finger().display_value()
        assert 3 == strings[1].fret()
        assert "3" == strings[1].finger().display_value()
        assert 2 == strings[2].fret()
        assert "2" == strings[2].finger().display_value()
        assert 0 == strings[3].fret()
        assert "" == strings[3].finger().display_value()
        assert 1, strings[4].fret()
        assert "1" == strings[4].finger().display_value()
        assert 0 == strings[5].fret()
        assert "" == strings[5].finger().display_value()
