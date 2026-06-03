import rofretta.core.voicings as voicings
import rofretta.detection.relationship.relationship_builder as builder
from rofretta.core.voicing import Voicing


class NoteRelationshipDetectionAlgorithm:
    def __init__(self, signatures):
        self._sig_by_size = {}
        for sig in signatures:
            size = len(sig.signature())
            if size not in self._sig_by_size:
                self._sig_by_size[size] = []
            self._sig_by_size[size].append(sig)

    def detect(self, voicing):
        distinct_notes = set()
        for note in voicings.identify_partial_voicing(voicing):
            if not note.is_disabled():
                distinct_notes.add(note)

        relationships = builder.build_note_relationships(distinct_notes)
        exact_match_sigs = self._sig_by_size[len(distinct_notes) - 1]

        matches = []
        if len(exact_match_sigs) > 0:
            for sig in exact_match_sigs:
                for nr in relationships:
                    if nr.contains_all(sig.signature()):
                        matches.append(
                            Voicing(
                                nr.note(),
                                sig.match(),
                                voicings.catagorize(voicing.strings()),
                                voicing.strings(),
                                voicing.instrument(),
                            )
                        )

        return matches

    def __str__(self):
        return "NoteRelationshipDetector"
