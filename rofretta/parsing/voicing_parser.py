import logging

import rofretta.core.notes as notes
import rofretta.core.voicings as voicings
from rofretta.core.chord_type import ChordType
from rofretta.core.instrument_string import InstrumentString
from rofretta.core.voicing import Voicing

logger = logging.getLogger(__name__)


def create_parser(tuning):
    def parser(line):
        try:
            if line is not None:
                pieces = line.split()
                if len(pieces) != 4:
                    raise Exception(
                        f"Should of had a finger, fret, root note,  and core name section. Found length={len(pieces)}"
                    )

                frets = parse_ints(pieces[0], tuning.num_strings())
                fingers = parse_ints(pieces[1], tuning.num_strings())

                strings = assemble(frets, fingers, tuning)
                root = notes.note(pieces[2])
                chord = ChordType.by_short_name(pieces[3])
                voicing = voicings.catagorize(strings)

                return Voicing(root, chord, voicing, strings, tuning)

        except Exception as e:
            logger.debug("Error parsing line {} ", line, e)
            return None

    return parser


def clean_line(line):
    trimmed = line.strip()

    if trimmed.startswith("#") or "" == trimmed:
        return None

    return trimmed


def parse(line, tuning):
    return create_parser(tuning)(clean_line(line))


def parse_strings_no_frets(strings, tuning):
    return assemble(parse_ints(strings, tuning.num_strings()), [], tuning)


def parse_ints(strings, size):
    retval = []
    index = 0
    carry_over = False

    for c in strings.strip():
        if c == "x":
            retval.append(-1)
            index = index + 1
            carry_over = False
        elif c in ["!", "|"]:
            carry_over = True
        else:
            retval.append(int(c))
            if carry_over:
                retval[index] = retval[index] + 10
            carry_over = False
            index = index + 1

    return retval


def assemble(frets, fingers, tuning):
    strings = []
    for i in range(tuning.num_strings()):
        fret = frets[i]
        finger = -1
        if i < len(fingers):
            finger = fingers[i]
        strings.append(InstrumentString(fret, finger))
    return strings
