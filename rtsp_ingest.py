import cv2
from datetime import datetime
from typing import Iterator, Tuple, Optional

def open_capture(rtsp_url: str) -> cv2.VideoCapture:
    cap = cv2.VideoCapture(rtsp_url)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open stream: {rtsp_url}")
    return cap

def frames(cap: cv2.VideoCapture) -> Iterator[Tuple[int, datetime, any]]:
    """
    Yields: (frame_index, ts_utc, frame_bgr)
    """
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok or frame is None:
            # stream glitch; caller can decide what to do
            break
        yield idx, datetime.utcnow(), frame
        idx += 1

def get_stream_info(cap: cv2.VideoCapture) -> dict:
    return {
        "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0),
        "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0),
        "fps": float(cap.get(cv2.CAP_PROP_FPS) or 0.0),
    }
