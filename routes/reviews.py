from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select, func
from models import Review, ReviewCreate, ReviewRead, ReviewUpdate
from database import get_session


router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("/", response_model=ReviewRead)
def create_review(review: ReviewCreate, session: Session = Depends(get_session)):
    """Create a new review in the database."""
    db_review = Review(**review.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review

@router.get("/", response_model=list[ReviewRead])
def list_reviews(
    play_name: str | None = Query(None, description="Filter reviews by play name"),
    skip: int = Query(0, ge=0, description="Number of reviews to skip"), # also called offset
    limit: int = Query(10, ge=1, le=100, description="Maximum number of reviews to return"), # also called page size
    session: Session = Depends(get_session)
):
    """List reviews with optional filtering by play name and pagination."""
    query = select(Review)
    if play_name:
        query = query.where(Review.play_name == play_name)
        
    query = query.offset(skip).limit(limit)
    reviews = session.exec(query).all()
    return reviews