
class UnidentifiedVoicing():
    def __init__(self, strings, tuning):
        self._tuning = tuning
        self._strings = strings

    def strings(self):
        return self._strings

    def tuning(self):
        return self._tuning

    def fingering(self, index):
        if index > -1 and index < len(self.strings):
            return self.strings.get(index)
        else:
            raise Exception("Fingering index out of bounds.")

    def finger_display_value(self, index):
        """ generated source for method getFingerDisplayValue """
        if index > -1 and index < len(self.strings):
            return self.strings.get(index).getFinger().getDisplayValue()
        else:
            raise Exception("Fingering index out of bounds.")

    def fret_display_value(self, index):
        """ generated source for method getFretDisplayValue """
        if index > -1 and index < len(self.strings):
            return "" + self.strings.get(index).getFret()
        else:
            raise Exception("Fingering index out of bounds.")

    def fret(self, which_string):
        """ generated source for method getFret """
        return self.strings.get(which_string).getFret()

    def finger(self, which_string):
        """ generated source for method getFinger """
        return self.strings.get(which_string).getFinger()

    def midi_note(self, which_string):
        """ generated source for method midiNoteforString """
        string = self.strings.get(which_string)
        if not string.isDisabled():
            return string.getFret() + self.getTuning().getStringTunings().get(which_string)
        return None
