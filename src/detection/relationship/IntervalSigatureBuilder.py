import core.ChordType as ChordType
from detection.relationship.BasicChordSignature import BasicChordSignature


def chordIntervals():
    sigs = []
    for chord_type in ChordType.by_name.values():
        bcs = BasicChordSignature(chord_type)
        sigs.append(bcs)

    return sigs


def allIntervals():
    return chordIntervals()
