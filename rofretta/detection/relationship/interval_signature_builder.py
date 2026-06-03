from rofretta.core.chord_type import ChordType
from rofretta.detection.relationship.basic_chord_signature import BasicChordSignature


def chord_intervals():
    sigs = []
    for chord_type in ChordType:
        bcs = BasicChordSignature(chord_type)
        sigs.append(bcs)

    return sigs


def all_intervals():
    return chord_intervals()
