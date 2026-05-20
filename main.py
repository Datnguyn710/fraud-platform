from fastapi import FastAPI

from database.connection import engine
from database.models import Base

from app.upload import router as upload_router
from app.auth import router as auth_router
from app.match import router as match_router
from app.osint import router as osint_router

app = FastAPI(
    title="Fraud Link Analysis Platform"
)

# tạo tables
Base.metadata.create_all(bind=engine)

# routers
app.include_router(upload_router)

app.include_router(auth_router)

app.include_router(match_router)

app.include_router(osint_router)

@app.get("/")
def root():

    return {
        "status":"running",
        "project":"Fraud Platform"
    }