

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

def _within_three_years(year: int) -> int:
    """
    Reject release years more than 3 years after the current year.
    Runs as an `AfterValidator` so the cutoff evaluates per request instead of freezing at startup.
    """
    year_now = datetime.now(timezone.utc).year
    if year > year_now + 3: 
        raise ValueError("Release year must be within 3 years from current year.")
    return year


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

ReleaseYear = Annotated[
    int,
    Field(
        ge=1900, 
        examples=[1999],
        description="Movie Release Year"
    ),
    AfterValidator(_within_three_years)
    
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
    release_year: ReleaseYear
    director_id: PositiveId | None = None
    
class MovieOutCreated(BaseModel):
    movie_id: PositiveId
    title: MovieTitle
    release_year: ReleaseYear
    director_id: PositiveId | None
    rating: None = None
    
    
class MovieUpdate(BaseModel):
    title: MovieTitle | None = Field(default=None, examples=[""])
    release_year: ReleaseYear | None = Field(default=None, examples=[""])
    director_id: PositiveId | None = Field(default=None, examples=[""])
    
    @field_validator("title", "release_year", "director_id", mode="before")
    @classmethod
    def empty_string_to_none(cls, value):
        if isinstance(value, str) and not value.strip():
            return None
        return value
    
    @model_validator(mode="after")
    def at_least_one_field(self):
        if all(value is None for value in (self.title, self.release_year, self.director_id)):
            raise ValueError("At least one field is required to Update.")
        return self
    
    def get_update_fields(self) -> dict:
        """Returns requested field updates from the client's request"""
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
        
        
class MovieOutCreated(BaseModel):
    """Returned when creating new movie."""
    
    movie_id: PositiveId
    title: MovieTitle
    release_year: ReleaseYear
    director_id: PositiveId | None
    rating: None = None

        
        
class MovieOutShort(BaseModel):
    """Returned when listing directors with a list of his movies."""
    
    movie_id: PositiveId
    title: MovieTitle
    release_year: ReleaseYear
    rating: Rating | None
    
    @classmethod
    def from_query_result(cls, id, title, release_year, rating):
        return cls(
            movie_id = id,
            title = title,
            release_year = release_year,
            rating = rating
        )


class MovieOutFull(BaseModel):
    """Returned when requesting movies by id."""
    
    movie_id: PositiveId
    title: MovieTitle
    release_year: ReleaseYear
    rating: Rating | None
    director: DirectorOut | None
    
    @classmethod
    def from_query_result(
        cls,
        id: int,
        title: str,
        release_year: int,
        rating: float | None,
        director: DirectorOut | None
    ):
        return cls(
            movie_id=id,
            title=title,
            release_year=release_year,
            rating=rating,
            director=director
        )
        
    
