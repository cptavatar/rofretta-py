class BasicCodeSignature():
    private
    final
    ChordType
    type;
    private
    List < Interval > intervals = new
    ArrayList <> ();

    public
    BasicChordSignature(ChordType
    type) {
        this.type = type;
    for (Interval interval: type.getIntervals()) {
    if (interval.offset() > 12) {
    intervals.add(Interval.intervalByInt(interval.offset() - 12));
    } else {
    intervals.add(interval);
    }

    }
    }
