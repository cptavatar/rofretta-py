class Finger():

    def __init__(self, id):
        self._id = id

    def id(self):
        return self._id

    def display_value(self):
        if self._id > 0:
            return str(self._id)
        return ""

UNKNOWN = Finger(-1)
INDEX = Finger(1)
MIDDLE = Finger(2)
RING = Finger(3)
LITTLE = Finger(4)
THUMB = Finger(5)

fingers = [UNKNOWN, INDEX, MIDDLE, RING, LITTLE, THUMB]
by_id = {}

for finger in fingers:
    by_id[finger.id()] = finger
