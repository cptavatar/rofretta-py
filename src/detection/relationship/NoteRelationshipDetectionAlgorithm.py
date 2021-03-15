import core.voicings as voicings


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
        exact_match_sigs = sig_by_size.get(distinct_notes.size() - 1);

        List < Voicing > matches = new
        ArrayList <> ();
        if (exactMatchSigs != null) {
        for (IntervalSignature sig: exactMatchSigs) {
        for (NoteRelationship nr: relationships) {
        if (nr.containsAll(sig.signature())) {
        matches.add(new Voicing(nr.getNote(), sig.match(), VoicingService.catagorize(voicing.getStrings()), voicing.getStrings(), voicing.getTuning()));
        }
        }
        }
        }
        return Optional.of(matches);
        }

        def __str__(self):
            return "NoteRelationshipDetector"
