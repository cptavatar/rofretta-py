import detection.relationship.NoteRelationship as NoteRelationship
import core.notes as notes


def buildNoteRelationships(note_set):
    note_map = {}
    for note in note_set:
        note_map[note] = NoteRelationship(note)

    for relationship in note_map.values():
        note = relationship.getNote()
        for comparison in note_set:
            if note != comparison:
                relationship.add(notes.interval_between(note, comparison), note_map.get(comparison));

    return note_map.values()
