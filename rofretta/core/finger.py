from enum import IntEnum


class Finger(IntEnum):
    UNKNOWN = -1
    INDEX = 1
    MIDDLE = 2
    RING = 3
    LITTLE = 4
    THUMB = 5

    def display_value(self):
        if self.value > 0:
            return str(self.value)
        return ""

    @classmethod
    def by_id(cls, value):
        if value in finger_by_id:
            return finger_by_id[value]
        raise ValueError(f"Unknown finger id {value}")


finger_by_id = {}
for finger in Finger:
    finger_by_id[finger.value] = finger
