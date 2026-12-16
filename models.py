from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone


# This is the main model for the Review table in the database
class Review(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    play_name: str = Field(index=True)
    reviewer_name: str
    rating: int = Field(ge=1, le=5)  # Rating between 1 and 5
    comment: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# This is used for just a validation of the request body when creating a new review
class ReviewCreate(SQLModel):
    play_name: str
    reviewer_name: str
    rating: int = Field(ge=1, le=5)  # Rating between 1 and 5
    comment: str


# This is used for returning the review data in the response
class ReviewRead(SQLModel):
    id: int
    play_name: str
    reviewer_name: str
    rating: int
    comment: str
    created_at: datetime


# This is used for updating an existing review
class ReviewUpdate(SQLModel):
    rating: Optional[int] = Field(default=None, ge=1, le=5)  # Rating between 1 and 5
    comment: Optional[str] = None