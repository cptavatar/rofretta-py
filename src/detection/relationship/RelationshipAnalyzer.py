import NoteRelationship
import RelationshipBuilder
import core.Note as Note
import core.NoteName as NoteName
import core.ChordType as ChordType
import core.notes as notes


def main():
    RelationshipBuilder
    builder = RelationshipBuilder()
    root = Note(NoteName.C, 0)
    for type in ChordType.by_name.values():
        results = builder.buildNoteRelationships(set(notes.notes(type, root)))
        NoteRelationship
        base = None
        for relationship in results:
            if nr.getNote() == root) {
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

if __name__ == "__main__":
    main()
