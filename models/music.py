from datetime import datetime

from sqlalchemy import BigInteger, Column, DateTime, Integer, String, Boolean, Text, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class MusicQueue(Base):
    __tablename__ = "music_queue"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(BigInteger, nullable=False, index=True)
    
    track_title = Column(String, nullable=False)
    track_artist = Column(String, nullable=True)
    track_duration = Column(Integer, default=0)
    track_url = Column(String, nullable=False)
    track_thumbnail = Column(String, nullable=True)
    
    requester_id = Column(BigInteger, nullable=False)
    requester_name = Column(String, nullable=True)
    
    position = Column(Integer, default=0)
    is_playing = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<MusicQueue(id={self.id}, track={self.track_title})>"


class Playlist(Base):
    __tablename__ = "playlists"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    owner_id = Column(BigInteger, nullable=False, index=True)
    group_id = Column(BigInteger, nullable=True, index=True)
    
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    tracks = Column(JSON, default=list)
    
    is_public = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Playlist(id={self.id}, name={self.name})>"
