import unittest

import cv2
import numpy as np


class TrackerTests(unittest.TestCase):
    def test_csrt_tracks_synthetic_frame(self):
        frame = np.zeros((240, 320, 3), dtype=np.uint8)
        cv2.rectangle(frame, (80, 60), (150, 140), (255, 255, 255), -1)
        cv2.circle(frame, (105, 90), 10, (0, 100, 255), -1)
        tracker = cv2.TrackerCSRT_create()
        tracker.init(frame, (80, 60, 70, 80))
        success, box = tracker.update(frame.copy())
        self.assertTrue(success)
        self.assertGreater(box[2], 0)
        self.assertGreater(box[3], 0)


if __name__ == "__main__":
    unittest.main()
