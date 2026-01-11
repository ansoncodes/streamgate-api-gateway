from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging
import time
from app.config import settings
from app.database import engine, Base
from app.routes import auth, proxy, analytics
from app.middleware.rate_limit import RateLimitMiddleware
from app.middleware.caching import CachingMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("starting streamgate api gateway")
    Base.metadata.create_all(bind=engine)
    logger.info("database tables created")
    yield
    logger.info("shutting down streamgate api gateway")


app = FastAPI(
    title="StreamGate API Gateway",
    description="high-performance api gateway with rate limiting, caching, and analytics",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else [],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(RateLimitMiddleware)
app.add_middleware(CachingMiddleware)

app.include_router(auth.router)
app.include_router(proxy.router)
app.include_router(analytics.router)


@app.get("/")
async def root():
    return {
        "name": "StreamGate API Gateway",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "environment": settings.ENVIRONMENT,
    }


@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = (time.time() - start_time) * 1000
    
    logger.info(
        f"{request.method} {request.url.path} - {response.status_code} - {duration:.2f}ms"
    )
    
    return response