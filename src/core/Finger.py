class Finger():

    def __init__(self, id):
        self._id = id

    def id(self):
        return self._id


UNKNOWN = Finger(-1)
INDEX = Finger(1)
MIDDLE = Finger(2)
RING = Finger(3)
LITTLE = Finger(4)
THUMB = Finger(5)

fingers = [UNKNOWN, INDEX, MIDDLE, RING, LITTLE, THUMB]
fingers_by_id = {}

for finger in fingers:
    fingers_by_id[finger.id()] = finger
