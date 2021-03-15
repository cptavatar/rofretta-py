import core.ChordType as ChordType
from detection.relationship.BasicChordSignature import BasicChordSignature


def chordIntervals():
    sigs = []
    for type in ChordType.by_name.values():
        bcs = BasicChordSignature(type)
        sigs.add(bcs)

    return sigs


def allIntervals():
    return chordIntervals()
