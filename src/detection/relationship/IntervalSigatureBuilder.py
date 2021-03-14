class IntervalSignatureBuilder():
    public
    static
    List < IntervalSignature > chordIntervals()
    {
        List < IntervalSignature > sigs = new
    ArrayList <> ();
    for (ChordType type: ChordType.values()) {
    BasicChordSignature bcs = new BasicChordSignature(type);
    sigs.add(bcs);
    }
    return sigs;
    }

    public
    static
    List < IntervalSignature > allIntervals()
    {
    return chordIntervals();

}
