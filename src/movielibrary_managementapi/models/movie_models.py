

from pydantic import BaseModel, Field, StringConstraints, AfterValidator
from typing import Annotated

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
# -   Reusable Field Types (Validation & OpenAPI Metadata)  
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

Title = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=128),
    Field(examples=["Harry Potter"],description="Movie Title Text")
]

Director = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=2, max_length=128)
]

ReleaseDate = Annotated[
    date,
    Field(
        ge=date(1900, 1, 1),
        lt=date.now(timezone.utc) + timedelta(days=365),
        examples=[date(2001, 10, 16)],
        description="Movie Realease Date"
    ),
    AfterValidator(_within_one_year)
    
]

Rating = Annotated[
    float,
    Field(ge=0, examples=[8.5], description="Movie Rating From 'API-name' API")
]


# ------------------------------------------------------------------------
# -   Pydantic Models
# ------------------------------------------------------------------------

# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #
# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #
# -- --- --- IN --- --- -- ## -- --- --- IN --- --- -- #




# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #
# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #
# -- --- --- OUT --- --- -- ## -- --- --- OUT --- --- -- #