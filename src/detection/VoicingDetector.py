import core.Instrument as Instrument
import parsing.voicing_parser as VoicingParser
from core.UnidentifiedVoicing import UnidentifiedVoicing
from detection.NoteSetSizeDetector import NoteSetSizeDetector


class VoicingDetector:

    def __init__(self, algorithm=NoteSetSizeDetector()):
        self._algorithm = algorithm

    def detect(self, input):
        voicing = input
        if isinstance(input, str):
            voicing = UnidentifiedVoicing(VoicingParser.parse_strings_no_frets(input, Instrument.GUITAR_STANDARD),
                                          Instrument.GUITAR_STANDARD)
        return self._algorithm.detect(voicing)

    def __str__(self):
        return self.algorithm.__str__()
