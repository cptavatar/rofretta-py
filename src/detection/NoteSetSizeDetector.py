from core.Voicing import Voicing
import core.voicings as voicings
import core.notes as notes
import core.ChordType as ChordType

class NoteSetSizeDetector():

    def detect(self, voicing):
        distinct_notes = set(voicings.identify_partial_voicing(voicing).filter(lambda n: n.isDisabled()))

        enharmonic_set = set()
        for note in distinct_notes:
            enharmonic_set.add(note.enharmonic_value())


        types = ChordType.by_size(len(distinct_notes))
        retval = []
        if types.isPresent():


            for chord_type in types:
                for root in distinct_notes:
                    potential_match = set()
                    for note in notes.notes(chord_type, root):
                        set.add(note.enharmonic_value())
                    if enharmonic_set == potential_match:
                        candidate = Voicing(root, chord_type, voicings.catagorize(voicing.getStrings()), voicing.getStrings(), voicing.getTuning())
                        retval.append(candidate)
        return retval

    def __str__():
        return "NoteSetSizeDetector"
