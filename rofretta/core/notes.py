from rofretta.core.interval import Interval
from rofretta.core.note import Note
from rofretta.core.note_name import NoteName


def note(value):
    if isinstance(value, str):
        return note_for_str(value)
    if isinstance(value, int):
        return note_for_int(value)
    raise ValueError("unsupported type")


def note_for_str(note_str):
    root = NoteName.DISABLED
    modifier = 0

    for c in note_str.strip():
        if c in ["C", "D", "E", "F", "G", "A", "B"]:
            root = NoteName.by_name(c)

        elif c == "\u266F" or c == "#":
            modifier = modifier + 1

        elif c == "\u266D" or c == "b":
            modifier = modifier - 1
    return Note(root, modifier)


def note_for_int(midi_value):
    if not midi_value:
        return Note(NoteName.DISABLED, 0)

    base_value = midi_value % 12
    modifier = 0
    name = NoteName.by_offset(base_value)
    if name is not None:
        return Note(name, modifier)
    else:
        return Note(NoteName.by_offset(base_value - 1), 1)


def notes_for_voicing(voicing):
    notes = []
    strings = voicing.strings()
    for index in range(0, len(strings)):
        notes.append(note_for_int(voicing.midi_note(index)))
    return notes


def notes(type, root):
    notes = []
    notes.append(root)
    for interval in type.intervals():
        notes.append(transpose(interval, root))
    return notes


def transpose(interval, root):
    name = root.root()
    index = (name.index() + interval.steps()) % 7
    new_name = NoteName.by_index(index)
    root_value = root.enharmonic_value()
    new_note_base_value = Note(new_name, 0).enharmonic_value()
    if new_note_base_value < root_value:
        new_note_base_value = new_note_base_value + 12

    modifier = interval.offset() - (new_note_base_value - root_value)
    return Note(new_name, modifier)


def interval_between(start, end):
    if start.is_disabled() or end.is_disabled():
        raise Exception("Cannot determine interval of disable note")
    start_offset = start.offset()
    if start_offset > 11:
        start_offset = start_offset - 12
    end_offset = end.offset()
    if start_offset > end_offset:
        end_offset = end_offset + 12
    return Interval.by_size(end_offset - start_offset)
