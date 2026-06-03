import rofretta.core.instrument as Instrument
import rofretta.parsing.voicing_parser as VoicingParser
import test_base
from rofretta.core.chord_type import ChordType
from rofretta.core.note_name import NoteName


def test_parse():
    voicing = VoicingParser.parse("032010 x32x1x C maj", Instrument.GUITAR_STANDARD)

    assert voicing is not None

    assert ChordType.MAJOR == voicing.chord_type()
    test_base.assert_note(voicing.root(), NoteName.C, 0)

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
