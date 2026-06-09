# config.py

MAX_CORNERS = 50

MIN_TRACKS = 10

TRACK_LEN = 15

ERR_THRESHOLD = 20

FB_THRESHOLD = 1.0


FEATURE_PARAMS = dict(
    maxCorners=MAX_CORNERS,
    qualityLevel=0.01,
    minDistance=10,
    blockSize=7
)

LK_PARAMS = dict(
    winSize=(21, 21),
    maxLevel=3,
    criteria=(
        3,
        30,
        0.01
    )
)