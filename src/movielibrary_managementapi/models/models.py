

from pydantic import BaseModel, Field, StringConstraints, AfterValidator, field_validator, model_validator
from typing import Annotated
from models.enums import UserRole
from datetime import date, datetime, timezone, timedelta


"""
Requirements
    ID (auto-generated).
    Title (required).
    Director.
    Release year.
    Rating (may be None initially; will be enriched later).
    
"""


# ------------------------------------------------------------------------
# -   Custom Types – Using the annotated pattern
# ------------------------------------------------------------------------

def _within_one_year(value: date) -> date:
    """
    Ensure the parsed `date` is within 365 days of today (UTC).
    Runs as an `AfterValidator` so the cutoff evaluates per request instead of freezing at startup.
    """
    today_utc = datetime.now(timezone.utc).date()
    if value >= today_utc + timedelta(days=365):
        raise ValueError("Release date must be within 1 year from today.")
    return value


PositiveId = Annotated[
    int,
    Field(gt=0)
]

MovieTitle = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=128),
    Field(examples=["Harry Potter"],description="Movie Title Text")
]

DirectorName = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=2, max_length=128)
]

ReleaseDate = Annotated[
    date,
    Field(
        ge=date(1900, 1, 1), 
        examples=[date(2001, 10, 16)],
        description="Movie Realease Date"
    ),
    AfterValidator(_within_one_year)
    
]

Rating = Annotated[
    float,
    Field(ge=0, le=10, examples=[8.5], description="Movie Rating From 'API-name' API")
]


# ------------------------------------------------------------------------
# -   Pydantic Models
# ------------------------------------------------------------------------



# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #
# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #
# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #

class DirectorIn(BaseModel):
    name: DirectorName
   
    
class MovieIn(BaseModel):
    title: MovieTitle
    release_date: ReleaseDate
    director_id: PositiveId
    
    
class MovieUpdate(BaseModel):
    title: MovieTitle | None = Field(default=None, examples=[""])
    release_date: ReleaseDate | None = Field(default=None, examples=[""])
    director_id: PositiveId | None = Field(default=None, examples=[""])
    
    @field_validator("title", "release_date", "director_id", mode="before")
    @classmethod
    def empty_string_to_none(cls, value):
        if isinstance(value, str) and not value.strip():
            return None
        return value
    
    @model_validator(mode="after")
    def at_least_one_field(self):
        if all(value is None for value in (self.title, self.release_date, self.director_id)):
            raise ValueError("At least one field is required to Update.")
        return self
    
    def get_update_fields(self) -> dict:
        return self.model_dump(
            exclude_unset = True,
            exclude_none = True
        )



# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #
# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #
# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #

class AuthTokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    
class UserMeOut(BaseModel):
    username: str
    user_role: UserRole

class DirectorOut(BaseModel):
    director_id: PositiveId
    name: DirectorName
    
    @classmethod
    def from_query_result(cls, id: int, name: str):
        return cls(
            director_id = id,
            name = name
        )
    
class DirectorWithMoviesOut(DirectorOut):
    movies: list[MovieOutShort]
    
    @classmethod
    def from_query_result(cls, id, name, movies):
        return cls(
            director_id = id,
            name = name,
            movies = movies
        )
        
class MovieOutShort(BaseModel):
    movie_id: PositiveId
    title: MovieTitle
    rating: Rating
    
    @classmethod
    def from_query_result(cls, id, title, rating):
        return cls(
            movie_id = id,
            title = title,
            rating = rating
        )


class MovieOutFull(BaseModel):
    movie_id: PositiveId
    title: MovieTitle
    release_date: ReleaseDate
    rating: Rating
    director: DirectorOut