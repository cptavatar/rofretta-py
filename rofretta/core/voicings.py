import rofretta.core.notes as notes
from rofretta.core.voicing_type import VoicingType


def identify_partial_voicing(voicing):
    identified = []
    for string in range(len(voicing.strings())):
        note_num = voicing.midi_note(string)
        if note_num is not None:
            note = notes.note(note_num)
            if note is not None:
                identified.append(note)
    return identified


def catagorize(strings):
    muted_found = False

    for string in strings:
        if string.fret() == 0:
            return VoicingType.OPEN
        if string.fret() == -1:
            muted_found = True

    if muted_found:
        return VoicingType.MOVABLE_SHAPE

    return VoicingType.BAR
