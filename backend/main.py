from fastapi import FastAPI
from database import Base, engine
from routers import devices, events, auth, tenants

Base.metadata.create_all(bind=engine)

app = FastAPI(title="OpenFirstAid Cloud API", version="0.2.0")

app.include_router(devices.router)
app.include_router(events.router)
app.include_router(auth.router)
app.include_router(tenants.router)

@app.get("/")
def root():
    return {"message": "OpenFirstAid Cloud API running"}
