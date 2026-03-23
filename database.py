

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-61d3d234f7684691a692f3173dcdc938-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQwMDY2OTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwYjA5LWMzMDEtNzFkNC04OWU1LTI3MDM1MmM4YmM4OCJdfSwicnciOnsibnMiOlsiMDE5ZDBiMDktYzMwMS03MWQ0LTg5ZTUtMjcwMzUyYzhiYzg4Il19fSwicmlkIjoiMWIyZTBmYTEtOWRiNi00Mzk5LThmOTktODRkMTk2NDhiY2M2In0.afJf6C6va56Ij7wXAKFF2SKU3NnbUjPt7JqvK6tUCz_yhdQtAa45ibEvMoxUVmfZEkAJ3syXxhevOKrWjPsNCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

