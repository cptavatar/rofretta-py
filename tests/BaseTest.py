class BaseTest():
    def assert_note(self, note, name, modifier):
        assert name == note.root()
        assert modifier == note.modifier()

    def assert_note_names(self, notes, names):
        assert len(notes) == len(names)
        for i in range(len(notes) - 1):
            assert str(notes[i]) == names[i]
