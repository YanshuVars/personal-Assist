from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Import routers
from routers import chat, ingest, summary, doctors, reports, profiles, logs

app = FastAPI(
    title="MedicFriend API",
    description="AI-Powered Personal Health Companion Backend",
    version="1.0.0"
)

# CORS — allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development; restrict in production
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Register routers
app.include_router(profiles.router, prefix="/api/profiles", tags=["Profiles"])
app.include_router(logs.router, prefix="/api/logs", tags=["Health Logs"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(ingest.router, prefix="/api/ingest", tags=["Ingestion"])
app.include_router(summary.router, prefix="/api/summary", tags=["Doctor Summary"])
app.include_router(doctors.router, prefix="/api/doctors", tags=["Doctor Finder"])
app.include_router(reports.router, prefix="/api/reports", tags=["Lab Reports"])


@app.get("/")
async def root():
    return {"status": "ok", "message": "MedicFriend API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
