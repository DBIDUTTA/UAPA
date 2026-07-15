from contextlib import asynccontextmanager
from time import perf_counter

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger


# -----------------------------
# Application Lifecycle
# -----------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting UAPA Backend...")
    yield
    logger.info("🛑 Shutting down UAPA Backend...")


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(
    title="Universal Autonomous Procurement Agent (UAPA)",
    description="AI-powered multi-agent procurement platform",
    version="1.0.0",
    lifespan=lifespan,
)

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Request Logging Middleware
# -----------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = perf_counter()

    response = await call_next(request)

    duration = perf_counter() - start

    logger.info(
        f"{request.method} {request.url.path} "
        f"Status={response.status_code} "
        f"Time={duration:.4f}s"
    )

    return response


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to Universal Autonomous Procurement Agent",
        "version": "1.0.0",
        "status": "running",
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy"
    }