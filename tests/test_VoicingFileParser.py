import parsing.VoicingFileParser as VoicingFileParser
from BaseTest import BaseTest
import core.NoteName as NoteName
import core.ChordType as ChordType


class VoicingFileParserTest(BaseTest):

    def test_parse_file(self):
        path = "./chords.txt"
        voicings = VoicingFileParser.parseFile(path)
        assert 1 == len(voicings)
        voicing = voicings[0]
        assert ChordType.MAJOR == voicing.getChordType()
        self.assert_note(voicing.getRoot(), NoteName.C, 0)
