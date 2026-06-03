#!/usr/bin/env python3

import sys

from rofretta.detection.voicing_detector import VoicingDetector
import rofretta.core.instrument as instrument
from rofretta.core.notes import notes_for_voicing
import rofretta.parsing.voicing_parser as voicing_parser
from rofretta.core.unidentified_voicing import UnidentifiedVoicing


voicing = UnidentifiedVoicing(
    voicing_parser.parse_strings_no_frets(sys.argv[1], instrument.GUITAR_STANDARD),
    instrument.GUITAR_STANDARD,
)
print(f"Given input string {sys.argv[1]}")
notes = notes_for_voicing(voicing)
notes_str = [str(note) for note in notes ]

print(f"Working on identifying {notes_str}")

voicings = VoicingDetector().detect(voicing)

for voicing in voicings:
    print(f"{voicing.root()} {voicing.chord_type().friendly_name()}")
