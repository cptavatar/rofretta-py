import rofretta.detection.relationship.relationship_builder as builder
from rofretta.core.chord_type import ChordType
import rofretta.core.note as Note
import rofretta.core.notes as notes
from rofretta.core.note_name import NoteName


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
