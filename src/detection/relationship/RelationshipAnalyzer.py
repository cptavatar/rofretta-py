import RelationshipBuilder as builder
import core.ChordType as ChordType
import core.Note as Note
import core.notes as notes
from core.NoteName import NoteName


def main():
    root = Note(NoteName.C, 0)
    for type in ChordType.by_name.values():
        results = builder.buildNoteRelationships(set(notes.notes(type, root)))
        base = None
        for relationship in results:
            if relationship.getNote() == root:
                base = relationship

        intervals = base.intervals()
        for i in intervals:
            match = 0
            for nr in notes:
                if nr.contains(i):
                    match = match + 1
                print(f" - {i.name()} {match}/{len(intervals)}")


if __name__ == "__main__":
    main()
