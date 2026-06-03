public
static
List < Note > notesForScale(Note
root, ScaleType
type) {
    List < Note > retval = new
ArrayList <> ();
retval.add(root);
for (Interval interval: type.getIntervals()) {
    retval.add(NoteFactory.note(interval, root));
}
return retval;
}
