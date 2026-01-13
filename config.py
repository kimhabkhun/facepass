from pydantic import BaseModel

class Settings(BaseModel):
    # Example RTSP:
    # rtsp://user:pass@192.168.1.10:554/stream1
    rtsp_url: str = "rtsp://YOUR_CAMERA_STREAM"
    camera_id: str = "CAM-001"

    # Save every N frames (e.g., 10 => ~3 fps if stream ~30fps)
    sample_every_n_frames: int = 10

    # Storage
    data_dir: str = "data"
    db_url: str = "sqlite:///./data/facepass.db"

settings = Settings()
