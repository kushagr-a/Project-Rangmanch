from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select, func
from models import Review, ReviewCreate, ReviewRead, ReviewUpdate
from database import get_session


router = APIRouter(prefix="/reviews", tags=["reviews"])

# CRUD operations for reviews
# this is route for creating a new review
@router.post("/", response_model=ReviewRead)
def create_review(review: ReviewCreate, session: Session = Depends(get_session)):
    """Create a new review in the database."""
    db_review = Review(**review.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review

# this is route for reading a review by its ID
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


# this is route for getting the average rating for a specific play
@router.get("/average/{play_name}")
def get_average_rating(play_name: str, session: Session = Depends(get_session)):
    """Get the average rating for a specific play."""
    cleaned_name = play_name.strip().lower()
    
    result = session.exec(
        select(func.avg(Review.rating), func.count(Review.id)).where(
            func.lower(Review.play_name) == cleaned_name
        )
    ).first()

    avg_rating, total_reviews = result

    if total_reviews == 0:
        raise HTTPException(status_code=404, detail="No reviews found for this play")

    return {
        "play_name": play_name,
        "average_rating": round(avg_rating, 2) if avg_rating is not None else None,
        "total_reviews": total_reviews
    }



# this is route for reading a review by its ID
@router.get("/{review_id}", response_model=ReviewRead)
def read_review(review_id: int, session: Session = Depends(get_session)):
    """Read a review by its ID."""
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


# this is route for updating a review by its ID
@router.patch("/{review_id}", response_model=ReviewRead)
def update_review(review_id: int, update: ReviewUpdate, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    update_data = update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(review, key, value)
        session.add(review)
        session.commit()
        session.refresh(review) 
    return review 


# this is route for deleting a review by its ID
@router.delete("/{review_id}")
def delete_review(review_id: int, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    session.delete(review)
    session.commit()
    return {"message": "Review deleted successfully", "review": review}
