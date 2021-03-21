from detection.NoteSetSizeDetector import NoteSetSizeDetector
from core.UnidentifiedVoicing import UnidentifiedVoicing
import parsing.VoicingParser as VoicingParser
import core.Instrument as Instrument


class VoicingDetector(object):

    def __init__(self, algorithm=NoteSetSizeDetector()):
        self._algorithm = algorithm

    def detect(self, input):
        voicing = input
        if isinstance(input, str):
            voicing = UnidentifiedVoicing(VoicingParser.parseStringsNoFrets(input, Instrument.GUITAR_STANDARD),
                                          Instrument.GUITAR_STANDARD)
        return self._algorithm.detect(voicing)

    def __str__(self):
        return self.algorithm.__str__()
