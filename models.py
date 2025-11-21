from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class Word(Base):
    __tablename__ = "words"

    id = Column(Integer, primary_key=True, index=True)
    word = Column(String(255))
    difficulty_level = Column(String(50))


class PracticeSubmission(Base):
    __tablename__ = "practice_submissions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    word_id = Column(Integer, index=True)
    submitted_sentence = Column(String(500))
    score = Column(Integer)
    timestamp = Column(DateTime, default=datetime.utecnow)

