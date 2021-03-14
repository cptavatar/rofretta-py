class NoteRelationshipDetector():
    public
    NoteRelationshipDetectionAlgorithm(List < IntervalSignature > signatures)
    {
    for (IntervalSignature sig: signatures) {
        Integer size = sig.signature().size();
    if (sigBySize.containsKey(size)) {
    sigBySize.get(size).add(sig);
    } else {
    List < IntervalSignature > sigList = new ArrayList <> ();
    sigList.add(sig);
    sigBySize.put(size, sigList);
    }
    }

    }


@Override


public
Optional < List < Voicing >> detect(UnidentifiedVoicing
voicing) {
    Set < Note > distinctNotes = VoicingService.identifyPartialVoicing(voicing).stream()
    .filter((Note n) -> !n.isDisabled())
.collect(Collectors.toSet());

List < NoteRelationship > relationships = builder.buildNoteRelationships(distinctNotes);
List < IntervalSignature > exactMatchSigs = sigBySize.get(distinctNotes.size() - 1);

List < Voicing > matches = new
ArrayList <> ();
if (exactMatchSigs != null)
{
for (IntervalSignature sig: exactMatchSigs) {
for (NoteRelationship nr: relationships) {
if (nr.containsAll(sig.signature()))
{
    matches.add(new
Voicing(nr.getNote(), sig.match(), VoicingService.catagorize(voicing.getStrings()), voicing.getStrings(),
        voicing.getTuning()));
}
}
}
}
return Optional.of(matches);
}

@Override


public
String
toString()
{
return "NoteRelationshipDetector";
}
