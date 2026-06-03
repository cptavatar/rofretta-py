import rofretta.core.instrument as instrument
import rofretta.parsing.voicing_parser as voicing_parser
from rofretta.core.unidentified_voicing import UnidentifiedVoicing
from rofretta.detection.note_set_size_detector import NoteSetSizeDetector


class VoicingDetector:
    def __init__(self, algorithm=NoteSetSizeDetector()):
        self._algorithm = algorithm

    def detect(self, voicing):
        if isinstance(voicing, str):
            voicing = UnidentifiedVoicing(
                voicing_parser.parse_strings_no_frets(voicing, instrument.GUITAR_STANDARD),
                instrument.GUITAR_STANDARD,
            )
        if not isinstance(voicing, UnidentifiedVoicing):
            raise ValueError("Could not detect using %s", type(voicing))

        return self._algorithm.detect(voicing)

    def __str__(self):
        return self._algorithm.__str__()
