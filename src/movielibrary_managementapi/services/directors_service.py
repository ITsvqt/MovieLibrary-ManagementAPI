
from core.exceptions import UniqueConstraintError, ReferenceNotFoundError
from models.models import DirectorIn, DirectorOut, DirectorWithMoviesOut, MovieOutShort
from repositories import directors_repository



def create_director(new_director: DirectorIn) -> DirectorOut:
    """Try create new director in the database and 
    raise UniqueConstraintError(for colummn: director_name) if he already exists."""
    
    director_name = new_director.name
    director_with_name_already_exists_error = UniqueConstraintError(
        f"Director \'{director_name}\' already exists!"
    )

    #check before trying to insert , to skil id generations
    if directors_repository.get_director_by_name(director_name):
        raise director_with_name_already_exists_error
    
    try:
        generated_id = directors_repository.insert_director(director_name)
    except UniqueConstraintError as e:
        raise director_with_name_already_exists_error from e
    
    
    return DirectorOut.from_query_result(generated_id, director_name)
    
    
    
def get_all_directors(filter_by_name: str | None) -> list[DirectorOut]:
    """Search for directors by name if provided."""
    query_result = directors_repository.search_directors(filter_by_name)
    return [
        DirectorOut.from_query_result(*row)
        for row in query_result
    ]
    
   
    
def get_director_with_movies_by_id(id: int) -> DirectorWithMoviesOut:
    """Get director with a list of his movies."""
    
    query_result = directors_repository.get_director_with_movies(id)
    
    if not query_result:
        raise ReferenceNotFoundError(f"Director id \'{id}\' not found!")
    
    director_id, name = query_result[0][0:2]
    movies = []
    
    if query_result[0][2] is not None:
        movies = [
            MovieOutShort.from_query_result(
                *row[2:]
            )
            for row in query_result
        ]
    
    return DirectorWithMoviesOut.from_query_result(
        director_id,
        name,
        movies
    )
    
        
    