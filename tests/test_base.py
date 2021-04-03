def assert_note(note, name, modifier):
    assert name == note.root()
    assert modifier == note.modifier()


def assert_note_names(notes, names):
    assert len(notes) == len(names)
    for i in range(len(notes)):
        assert str(notes[i]) == names[i]
