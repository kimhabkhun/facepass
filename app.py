from fastapi import FastAPI
from datetime import datetime
import threading
import uuid

from config import settings
from db import make_engine, make_session_factory, Base
from models import FrameRecord
from rtsp_ingest import open_capture, frames, get_stream_info
from storage import ensure_dirs, save_frame_jpg

app = FastAPI(title="FacePass - Phase 1")

engine = make_engine(settings.db_url)
SessionLocal = make_session_factory(engine)

Base.metadata.create_all(bind=engine)
ensure_dirs(settings.data_dir)

_state = {
    "running": False,
    "session_id": None,
    "last_saved": None,
    "saved_count": 0,
    "stream_info": None,
    "error": None,
}

def ingest_loop():
    _state["error"] = None
    _state["saved_count"] = 0
    _state["last_saved"] = None

    session_id = _state["session_id"]
    try:
        cap = open_capture(settings.rtsp_url)
        _state["stream_info"] = get_stream_info(cap)

        with SessionLocal() as db:
            for idx, ts, frame in frames(cap):
                if not _state["running"]:
                    break

                # sample every N frames
                if idx % settings.sample_every_n_frames != 0:
                    continue

                path = save_frame_jpg(settings.data_dir, settings.camera_id, session_id, idx, frame)

                rec = FrameRecord(
                    camera_id=settings.camera_id,
                    session_id=session_id,
                    ts_utc=ts,
                    frame_index=idx,
                    image_path=path,
                )
                db.add(rec)
                db.commit()

                _state["last_saved"] = ts.isoformat() + "Z"
                _state["saved_count"] += 1

        cap.release()

    except Exception as e:
        _state["error"] = str(e)
    finally:
        _state["running"] = False

@app.post("/start")
def start():
    if _state["running"]:
        return {"ok": False, "message": "Already running", "state": _state}

    _state["running"] = True
    _state["session_id"] = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8]

    t = threading.Thread(target=ingest_loop, daemon=True)
    t.start()

    return {"ok": True, "message": "Started", "state": _state}

@app.post("/stop")
def stop():
    _state["running"] = False
    return {"ok": True, "message": "Stopping", "state": _state}

@app.get("/status")
def status():
    return {"ok": True, "state": _state}
