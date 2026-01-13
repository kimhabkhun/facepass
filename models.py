from sqlalchemy import String, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from db import Base

class FrameRecord(Base):
    __tablename__ = "frames"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    camera_id: Mapped[str] = mapped_column(String(64), index=True)
    session_id: Mapped[str] = mapped_column(String(64), index=True)
    ts_utc: Mapped[datetime] = mapped_column(DateTime, index=True)
    frame_index: Mapped[int] = mapped_column(Integer)
    image_path: Mapped[str] = mapped_column(String(512))
