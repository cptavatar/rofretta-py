class RelationshipBuilder():
    public
    List < NoteRelationship > buildNoteRelationships(Set < Note > notes)
    {
        Map < Note, NoteRelationship > noteMap = new
    HashMap <> ();

    for (Note x: notes) {
        noteMap.put(x, new NoteRelationship(x));
    }
    for (NoteRelationship nr: noteMap.values()) {
        Note
    n = nr.getNote();
    for (Note comparison: notes) {
    if (n != comparison) {
    nr.add(NoteService.intervalBetween(n, comparison), noteMap.get(comparison));
    }
    }
    }
    return new
    ArrayList <> (noteMap.values());
    }
