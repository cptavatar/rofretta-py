


class TestVoicingParser():
    def test_parse():
        opt = VoicingParser.parse("032010 x32x1x C maj", Instrument.GUITAR_STANDARD);

        assertTrue(opt.isPresent());
        Voicing voicing = opt.get();

        assertEquals(ChordType.MAJOR, voicing.getChordType());
        assertNote(voicing.getRoot(), NoteName.C, 0);

        List<InstrumentString> strings = voicing.getStrings();
        assertEquals(0, strings.get(0).getFret());
        assertEquals("", strings.get(0).getFinger().getDisplayValue());
        assertEquals(3, strings.get(1).getFret());
        assertEquals("3", strings.get(1).getFinger().getDisplayValue());
        assertEquals(2, strings.get(2).getFret());
        assertEquals("2", strings.get(2).getFinger().getDisplayValue());
        assertEquals(0, strings.get(3).getFret());
        assertEquals("", strings.get(3).getFinger().getDisplayValue());
        assertEquals(1, strings.get(4).getFret());
        assertEquals("1", strings.get(4).getFinger().getDisplayValue());
        assertEquals(0, strings.get(5).getFret());
        assertEquals("", strings.get(5).getFinger().getDisplayValue());