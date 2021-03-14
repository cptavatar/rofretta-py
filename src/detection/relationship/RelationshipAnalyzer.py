class RelationshipAnalyzer():
    public
    static
    void
    main(String[]
    args) {
        RelationshipBuilder
    builder = new
    RelationshipBuilder();
    Note
    root = new
    Note(NoteName.C, 0);
    for (ChordType type: ChordType.values()) {
    List < NoteRelationship > notes = builder.buildNoteRelationships(new HashSet <> (NoteFactory.notes(type, root)));
    NoteRelationship base = null;
    for (NoteRelationship nr: notes) {
    if (nr.getNote() == root)
    {
        base = nr;
    break;
    }
    }
    System.out.println(type.getPrettyName());
    List < Interval > intervals = base.intervals();
    for (Interval i: intervals) {
        int match = 0;
    for (NoteRelationship nr: notes) {
    if (nr.contains(i)) {
    match++;
    }

}
System.out.println(" - " + i.shortName() + " " + match + "/" + intervals.size());
}
}

}
