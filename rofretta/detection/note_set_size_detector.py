import rofretta.core.notes as notes
import rofretta.core.voicings as voicings
from rofretta.core.chord_type import ChordType
from rofretta.core.voicing import Voicing


class NoteSetSizeDetector:
    """
    The algorithm the NoteSetSizeDetector employs is to
    - gather a set of the distinct notes that are struck
    - find a set of candidate chords that have set.size notes
    - brute force check the possible candidates chords using each note of the set as a base,
    - see if we end up with the result set when we construct."""

    def detect(self, voicing):
        identified_notes = voicings.identify_partial_voicing(voicing)
        distinct_notes = set(filter(lambda n: not n.is_disabled(), identified_notes))

        enharmonic_set = set()
        for note in distinct_notes:
            enharmonic_set.add(note.enharmonic_value())

        retval = []

        types = ChordType.by_size(len(distinct_notes))
        if types is not None:
            for chord_type in types:
                for root in distinct_notes:
                    potential_match = set()
                    for note in notes.notes(chord_type, root):
                        potential_match.add(note.enharmonic_value())
                    if enharmonic_set == potential_match:
                        candidate = Voicing(
                            root,
                            chord_type,
                            voicings.catagorize(voicing.strings()),
                            voicing.strings(),
                            voicing.instrument(),
                        )
                        retval.append(candidate)
        return retval

    def __str__(self):
        return "NoteSetSizeDetector"
