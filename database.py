

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f664fc4f550b4dcf9b52c0325562d6be-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NTUyNzcsInAiOnsicm9hIjp7Im5zIjpbIjE3MmIwN2Q4LTE2MGMtNDg1Yy04YmUyLTU0NDFjYzc0NzdhYyJdfSwicnciOnsibnMiOlsiMTcyYjA3ZDgtMTYwYy00ODVjLThiZTItNTQ0MWNjNzQ3N2FjIl19fSwicmlkIjoiODZiY2MxYzEtOThhZC00YjljLTkwOWMtYmJjNTY5N2Y2NWY1In0.o8dkqqeITasL__NHBXnw-W_yJ6FR7s1GRzCJwDA-jWOBn-bChtP6LeJA6v9UIj_EDMTN88Re_6vz51BfOmXHAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

