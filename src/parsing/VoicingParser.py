import logging
import core.voicings as voicings
from core.Voicing import Voicing
import core.notes as notes
import core.ChordType as ChordType
from core.InstrumentString import InstrumentString

logger = logging.getLogger(__name__)


def createParser(tuning):
    def parser(line):
        try:
            if line is not None:
                pieces = line.split("\\s+")
                if len(pieces) != 4:
                    raise Exception(
                        "Should of had a finger, fret, root note,  and core name section. Found length=" + len(pieces));

                frets = parse_ints(pieces[0], tuning.getNumStrings());
                fingers = parse_ints(pieces[1], tuning.getNumStrings());

                strings = assemble(frets, fingers, tuning)
                root = notes.note(pieces[2])
                chord = ChordType.types_by_short_name[pieces[3]]
                voicing = voicings.catagorize(strings)

                return Voicing(root, chord, voicing, strings, tuning)

        except Exception as e:
            logger.debug("Error parsing line {} ", line, e);
            return None

    return parser


def trimAndFilterComments(line):
    trimmed = line.strip()

    if trimmed.startsWith("#") or "" == trimmed:
        return None

    return trimmed


def parse(line, tuning):
    return createParser(tuning).apply(trimAndFilterComments(line));


def parseStringsNoFrets(strings, tuning):
    return assemble(parse_ints(strings, tuning.getNumStrings()), [], tuning)


def parse_ints(strings, size):
    retval = []
    index = 0
    carry_over = False

    for c in strings.strip():
        if c == 'x':
            retval[index] = -1
            index = index + 1
            carry_over = False
        elif c in ['!', '|']:
            carry_over = True
        else:
            retval[index] = int(c)
            if carry_over:
                retval[index] = retval[index] + 10
            carry_over = False
            index = index + 1

    return retval


def assemble(frets, fingers, tuning):
    strings = []
    for i in range(tuning.getNumStrings()):
        strings.append(InstrumentString(frets[i], fingers[i]));
    return strings;
