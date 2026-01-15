from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .core.database import engine, Base
from .api import requirements, folders, links

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    requirements.router,
    prefix=f"{settings.API_V1_STR}/requirements",
    tags=["requirements"]
)
app.include_router(
    folders.router,
    prefix=f"{settings.API_V1_STR}/folders",
    tags=["folders"]
)
app.include_router(
    links.router,
    prefix=f"{settings.API_V1_STR}/links",
    tags=["links"]
)


@app.get("/")
def root():
    return {
        "message": "Welcome to RQMT API",
        "version": settings.VERSION,
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
