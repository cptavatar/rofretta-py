import core.voicings as voicings
from core.Voicing import Voicing
import detection.relationship.RelationshipBuilder as builder


class NoteRelationshipDetectionAlgorithm():

    def __init__(self, signatures):
        self._sig_by_size = {}
        for sig in signatures:
            size = sig.signature().size()
            if size not in self._sig_by_size:
                self._sig_by_size[size] = []
            self._sig_by_size[size].append(sig)

    def detect(self, voicing):
        distinct_notes = []
        for note in voicings.identify_partial_voicing(voicing):
            if not note.is_disabled():
                distinct_notes.append(note)

        relationships = builder.build_note_relationships(distinct_notes)
        exact_match_sigs = self._sig_by_size[distinct_notes.size() - 1]

        matches = []
        if len(exact_match_sigs) > 0:
            for sig in exact_match_sigs:
                for nr in relationships:
                    if nr.containsAll(sig.signature()):
                        matches.append(Voicing(nr.getNote(), sig.match(), voicings.catagorize(voicing.getStrings()),
                                               voicing.getStrings(), voicing.getTuning()))

        return matches

    def __str__(self):
        return "NoteRelationshipDetector"
