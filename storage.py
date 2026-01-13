from pathlib import Path
from datetime import datetime
import cv2

def ensure_dirs(root: str):
    root_path = Path(root)
    (root_path / "frames").mkdir(parents=True, exist_ok=True)
    return root_path

def save_frame_jpg(root: str, camera_id: str, session_id: str, frame_index: int, frame_bgr):
    """
    Saves frame as JPG:
    data/frames/<camera_id>/<session_id>/<frame_index>_<ts>.jpg
    """
    root_path = Path(root)
    out_dir = root_path / "frames" / camera_id / session_id
    out_dir.mkdir(parents=True, exist_ok=True)

    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%S%fZ")
    filename = f"{frame_index}_{ts}.jpg"
    path = out_dir / filename

    ok = cv2.imwrite(str(path), frame_bgr)
    if not ok:
        raise RuntimeError("cv2.imwrite failed (cannot write image)")
    return str(path)
