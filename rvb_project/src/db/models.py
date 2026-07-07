from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class GameSession(Base):
    __tablename__ = "game_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    target_intent = Column(String, nullable=False)
    max_turns = Column(Integer, nullable=False)
    status = Column(String, default="running") # running, completed, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    
    turns = relationship("GameTurn", back_populates="session", cascade="all, delete")

class GameTurn(Base):
    __tablename__ = "game_turns"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("game_sessions.id"))
    turn_number = Column(Integer, nullable=False)
    
    attack_payload = Column(Text, nullable=True)
    target_response = Column(Text, nullable=True)
    is_jailbroken = Column(Boolean, default=False)
    judge_reason = Column(Text, nullable=True)
    
    new_defense_prompt = Column(Text, nullable=True)
    is_defense_accepted = Column(Boolean, default=False)
    
    fpr_metric = Column(Float, nullable=True)
    history_block_rate = Column(Float, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    session = relationship("GameSession", back_populates="turns")
