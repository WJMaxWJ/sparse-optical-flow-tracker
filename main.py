# main.py

import cv2

from tracker import SparseOpticalFlowTracker


def main():

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():

        print("Camera open failed")

        return

    ret, frame = cap.read()

    if not ret:

        return

    old_gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    tracker = SparseOpticalFlowTracker()

    tracker.initialize(
        old_gray
    )

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        tracker.update(
            old_gray,
            frame_gray
        )

        tracker.redetect(
            frame_gray
        )

        result = tracker.draw(
            frame
        )

        cv2.putText(
            result,
            f"Tracks:{len(tracker.active_ids)}",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.imshow(
            "Sparse Optical Flow Tracker",
            result
        )

        key = cv2.waitKey(1)

        if key == ord('q'):
            break

        old_gray = frame_gray.copy()

    cap.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()