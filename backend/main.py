from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from config import settings
from routers import devices, events, auth, tenants

Base.metadata.create_all(bind=engine)

app = FastAPI(title="OpenFirstAid Cloud API", version="0.3.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN, "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(devices.router)
app.include_router(events.router)
app.include_router(auth.router)
app.include_router(tenants.router)

@app.get("/")
def root():
    return {"message": "OpenFirstAid Cloud API running"}

@app.get("/health")
def health():
    return {"status": "ok"}
