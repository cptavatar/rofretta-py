
class UnidentifiedVoicing():
    def __init__(self, strings, instrument):
        self._instrument = instrument
        self._strings = strings

    def strings(self):
        return self._strings

    def instrument(self):
        return self._instrument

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
        return self.strings[which_string].finger()

    def midi_note(self, which_string):
        string = self.strings()[which_string]
        if not string.is_disabled():
            return string.fret() + self._instrument.tunings()[which_string]
        return None
