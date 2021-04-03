from core.ChordType import ChordType
from detection.relationship.BasicChordSignature import BasicChordSignature


def chordIntervals():
    sigs = []
    for chord_type in ChordType:
        bcs = BasicChordSignature(chord_type)
        sigs.append(bcs)

    return sigs


def allIntervals():
    return chordIntervals()
