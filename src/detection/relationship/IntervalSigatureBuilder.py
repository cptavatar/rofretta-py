from core.ChordType import ChordType
from detection.relationship.BasicChordSignature import BasicChordSignature


def chord_intervals():
    sigs = []
    for chord_type in ChordType:
        bcs = BasicChordSignature(chord_type)
        sigs.append(bcs)

    return sigs


def all_intervals():
    return chord_intervals()
