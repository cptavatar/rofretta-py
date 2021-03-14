def NoteRelationship():
    private
    final
    Note
    note;
    private
    final
    Map < Interval, NoteRelationship > intervals = new
    HashMap <> ();

    public
    NoteRelationship(Note
    note) {
        this.note = note;
    }

    public
    void
    add(Interval
    i, NoteRelationship
    nr) {
        intervals.put(i, nr);
    }

    public
    Note
    getNote()
    {
    return note;
    }

    public
    NoteRelationship
    getRelatedNote(Interval
    i) {
    return intervals.get(i);

}

public
boolean
contains(Interval
i) {
return intervals.containsKey(i);
}

public
List < Interval > intervals()
{
return new
ArrayList <> (intervals.keySet());
}

public
boolean
containsAll(Collection < Interval > signature)
{
return intervals.keySet().containsAll(signature);
}
