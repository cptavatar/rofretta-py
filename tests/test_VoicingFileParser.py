import parsing.voicing_file_parser as VoicingFileParser
import test_base
from core.ChordType import ChordType
from core.NoteName import NoteName


def test_parse_file():
    path = "./tests/chords.txt"
    voicings = VoicingFileParser.parseFile(path)
    assert 1 == len(voicings)
    voicing = voicings[0]
    assert ChordType.MAJOR == voicing.chord_type()
    test_base.assert_note(voicing.root(), NoteName.C, 0)
