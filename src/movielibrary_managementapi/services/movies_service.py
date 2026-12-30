from models.models import DirectorOut, MovieIn, MovieOutFull, MovieOutShort, MovieOutCreated, MovieOutCreated
from repositories import movies_repository
from core.exceptions import (
    UniqueConstraintError,
    ForeignKeyConstraintError,
    ReferenceNotFoundError
)
from models.enums import SortOrder



def create_movie(new_movie: MovieIn) -> MovieOutCreated:
    """Try create new movie in the database or
    raise UniqueConstraintError(for columns: title + release_year) if it already exists."""
    
    title, release_year, director_id = new_movie.model_dump().values()
    movie_with_title_and_release_year_exists_error = UniqueConstraintError(
        f"Movie \'{title}\' released in {release_year} already exists!"
    )
    
    
    if movies_repository.get_movie_by_title_and_release_year(
        title, release_year
    ):
        raise movie_with_title_and_release_year_exists_error
    
    try:
        generated_id = movies_repository.insert_movie(
            title,
            release_year,
            director_id
        )
    except UniqueConstraintError as e:
        raise movie_with_title_and_release_year_exists_error from e
    except ForeignKeyConstraintError as e:
        raise ReferenceNotFoundError(f"Director \'{director_id}\' doesn\'t exist!") from e
    
    return MovieOutCreated(
        movie_id = generated_id,
        title = title,
        release_year = release_year,
        director_id = director_id
        )


def get_movie_by_id(movie_id: int) -> MovieOutFull:
    """Try find movie by id or
    raise ReferenceNotFoundError(movie_id)"""
    
    res = movies_repository.get_movie_by_id(movie_id)
    
    if not res:
        raise ReferenceNotFoundError(f"Movie with id \'{movie_id}\' not found.")

    row = res[0]
    director_model = None
    
    if row[4] is not None: #director is none
        director_model = DirectorOut.from_query_result(row[4], row[5])
        
    return MovieOutFull.from_query_result(
        *row[:4],
        director_model
    )
    
def get_all_movies(
    filter_by_name: str | None,
    sort_rating: SortOrder | None
    ) -> list[MovieOutShort]:
    """Get all movies and optionaly filter by name & sort by rating(asc/desc)"""
    
    query_result = movies_repository.search_movies(filter_by_name, sort_rating)
    return[
        MovieOutShort.from_query_result(*row)
        for row in query_result
    ]
    
def delete_movie(movie_id: int):
    
    if not movies_repository.delete_movie(movie_id):
        raise ReferenceNotFoundError(f"Movie with id \'{movie_id}\' not found.")