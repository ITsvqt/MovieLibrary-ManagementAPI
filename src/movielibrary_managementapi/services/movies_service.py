from models.models import MovieIn, MovieOutShort, MovieOutCreated, MovieOutCreated
from repositories import movies_repository
from core.exceptions import (
    UniqueConstraintError,
    ForeignKeyConstraintError,
    ReferenceNotFoundError
)



def create_movie(new_movie: MovieIn) -> MovieOutCreated:
    """Try create new movie in the database and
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
    