import rofretta.core.instrument as instrument
from rofretta.core.notes import notes_for_voicing
import rofretta.parsing.voicing_parser as voicing_parser
from rofretta.core.unidentified_voicing import UnidentifiedVoicing

def test_voicing_str_to_notes_str():
    open_c = "x32111"
    bar_d = "X57777"
    voicing = UnidentifiedVoicing(
        voicing_parser.parse_strings_no_frets(open_c, instrument.GUITAR_STANDARD),
        instrument.GUITAR_STANDARD,
    )
    notes = [str(note) for note in notes_for_voicing(voicing)]
    assert notes == ["X", "C", "E", "G#", "C", "F"]