# track.py

class Track:

    def __init__(self, track_id, pt):

        self.id = track_id

        self.history = [tuple(pt)]

    def add(self, pt):

        self.history.append(tuple(pt))

        if len(self.history) > 30:
            self.history.pop(0)

    def last_point(self):

        return self.history[-1]