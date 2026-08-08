import os
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from src.config import DATA_DIR

# 确保数据目录存在
os.makedirs(DATA_DIR, exist_ok=True)

# 数据库路径
db_path = os.path.join(DATA_DIR, "sui_an.db")

engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    conversations = relationship("Conversation", back_populates="user")

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    summary = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation")

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    agent_type = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

    conversation = relationship("Conversation", back_populates="messages")

class Database:
    def __init__(self):
        self.engine = engine
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def create_user(self, username: str) -> User:
        user = User(username=username)
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def get_user(self, username: str) -> User:
        return self.session.query(User).filter(User.username == username).first()

    def create_conversation(self, user_id: int, summary: str = "") -> Conversation:
        conversation = Conversation(user_id=user_id, summary=summary)
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    def add_message(self, conversation_id: int, role: str, content: str, agent_type: str = None) -> Message:
        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
            agent_type=agent_type
        )
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    def get_conversation_messages(self, conversation_id: int) -> list:
        return self.session.query(Message).filter(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at).all()

    def close(self):
        self.session.close()

db_instance = Database()

from src.models.vector_store import memory_store
