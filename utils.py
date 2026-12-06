import csv
import os
import time
from datetime import datetime

import cv2


def ensure_dirs(*paths):
    for p in paths:
        os.makedirs(p, exist_ok=True)


class FPSMeter:
    def __init__(self):
        self.prev = time.time()
        self.fps = 0.0

    def tick(self):
        now = time.time()
        dt = now - self.prev
        self.prev = now
        if dt > 0:
            self.fps = 0.9 * self.fps + 0.1 * (1 / dt) if self.fps else 1 / dt
        return self.fps


def draw_box(frame, box, track_id):
    x1, y1, x2, y2 = box
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 0), 2)
    cv2.putText(frame, f"ID {track_id}", (x1, max(y1 - 8, 15)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 200, 0), 2)
    cv2.circle(frame, ((x1 + x2) // 2, (y1 + y2) // 2), 4, (0, 0, 255), -1)


def draw_line(frame, line_y):
    w = frame.shape[1]
    cv2.line(frame, (0, line_y), (w, line_y), (0, 255, 255), 2)


def draw_panel(frame, count_in, count_out, now, fps):
    cv2.rectangle(frame, (10, 10), (230, 125), (0, 0, 0), -1)
    lines = [
        (f"IN: {count_in}", (0, 255, 0)),
        (f"OUT: {count_out}", (0, 120, 255)),
        (f"Now in frame: {now}", (255, 255, 255)),
        (f"FPS: {fps:.1f}", (200, 200, 200)),
    ]
    for i, (text, color) in enumerate(lines):
        cv2.putText(frame, text, (20, 35 + i * 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)


class CSVLogger:
    """Har IN/OUT event ko log.csv mein likhta hai."""

    def __init__(self, path):
        new_file = not os.path.exists(path)
        self.f = open(path, "a", newline="")
        self.w = csv.writer(self.f)
        if new_file:
            self.w.writerow(["time", "event", "track_id", "total_in", "total_out"])

    def log(self, event, track_id, total_in, total_out):
        self.w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                         event, track_id, total_in, total_out])
        self.f.flush()

    def close(self):
        self.f.close()