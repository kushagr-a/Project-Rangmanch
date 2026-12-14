from contextlib import asynccontextmanager
from fastapi import FastAPI
from uvicorn import lifespan
from database import create_tables
from routes.reviews import router as reviews_router


# Lifespan context manager for FastAPI application
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI application.

    This function is called when the application starts and stops. It creates the database tables
    when the application starts and can be used to perform any cleanup tasks when the application stops.
    """
    create_tables()  # Create tables when the application starts
    print("Application startup: Database tables created.")
    yield  # Yield control back to FastAPI to continue processing requests
    # Cleanup tasks can be performed here when the application stops
    print("Application shutdown: Cleanup tasks performed.")


# Initialize the FastAPI application with metadata and lifespan context manager
app = FastAPI(
    title="Project Rangmanch API",
    description="Threater review API for Pune Rangmanch",
    lifespan=lifespan,
)


# Include the reviews router for handling review-related endpoints
app.include_router(reviews_router)  

@app.get("/healthz")
def health_check():
    """Health check endpoint to verify that the API is running."""
    return {"message": "Welcome to rangmanch review API"}
