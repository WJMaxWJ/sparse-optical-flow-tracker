# tracker.py

import cv2
import numpy as np

from track import Track
from config import *


class SparseOpticalFlowTracker:

    def __init__(self):

        self.tracks = {}

        self.active_ids = []

        self.next_track_id = 0

    def detect_corners(self, gray, mask=None):

        return cv2.goodFeaturesToTrack(
            gray,
            mask=mask,
            **FEATURE_PARAMS
        )

    def initialize(self, gray):

        pts = self.detect_corners(gray)

        if pts is None:
            return

        for pt in pts.reshape(-1, 2):

            self.tracks[self.next_track_id] = Track(
                self.next_track_id,
                pt
            )

            self.active_ids.append(
                self.next_track_id
            )

            self.next_track_id += 1

    def update(self, old_gray, frame_gray):

        if len(self.active_ids) == 0:
            return

        pts_old = []

        for tid in self.active_ids:

            pts_old.append(
                self.tracks[tid].last_point()
            )

        pts_old = np.float32(
            pts_old
        ).reshape(-1, 1, 2)

        pts_new, st1, err1 = cv2.calcOpticalFlowPyrLK(
            old_gray,
            frame_gray,
            pts_old,
            None,
            **LK_PARAMS
        )

        if pts_new is None:
            self.active_ids = []
            return

        pts_back, st2, err2 = cv2.calcOpticalFlowPyrLK(
            frame_gray,
            old_gray,
            pts_new,
            None,
            **LK_PARAMS
        )

        fb_error = np.linalg.norm(
            pts_old - pts_back,
            axis=2
        ).reshape(-1)

        new_active = []

        for i, tid in enumerate(self.active_ids):

            if st1[i] != 1:
                continue

            if st2[i] != 1:
                continue

            if err1[i] > ERR_THRESHOLD:
                continue

            if fb_error[i] > FB_THRESHOLD:
                continue

            new_pt = pts_new[i].ravel()

            self.tracks[tid].add(new_pt)

            new_active.append(tid)

        self.active_ids = new_active

    def redetect(self, gray):

        if len(self.active_ids) >= MIN_TRACKS:
            return

        mask = np.ones(
            gray.shape,
            dtype=np.uint8
        ) * 255

        for tid in self.active_ids:

            x, y = self.tracks[tid].last_point()

            cv2.circle(
                mask,
                (int(x), int(y)),
                15,
                0,
                -1
            )

        new_pts = self.detect_corners(
            gray,
            mask
        )

        if new_pts is None:
            return

        for pt in new_pts.reshape(-1, 2):

            self.tracks[self.next_track_id] = Track(
                self.next_track_id,
                pt
            )

            self.active_ids.append(
                self.next_track_id
            )

            self.next_track_id += 1

    def draw(self, frame):

        trajectory = np.zeros_like(frame)

        for tid in self.active_ids:

            track = self.tracks[tid]

            pts = track.history

            for i in range(1, len(pts)):

                p1 = (
                    int(pts[i - 1][0]),
                    int(pts[i - 1][1]
                ))

                p2 = (
                    int(pts[i][0]),
                    int(pts[i][1])
                )

                cv2.line(
                    trajectory,
                    p1,
                    p2,
                    (0, 255, 0),
                    2
                )

        result = cv2.add(
            frame,
            trajectory
        )

        for tid in self.active_ids:

            x, y = self.tracks[tid].last_point()

            cv2.circle(
                result,
                (int(x), int(y)),
                3,
                (0, 0, 255),
                -1
            )

            cv2.putText(
                result,
                str(tid),
                (int(x) + 5, int(y) - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.4,
                (255, 0, 0),
                1
            )

        return result