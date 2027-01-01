from data.database import read_query, insert_query, delete_query, update_query
from models.enums import SortOrder


def get_movie_by_title_and_release_year(title: str, release_year: int) -> list[tuple] | list:
    """Empty lst means movie not found by (param[0]: title + param[1]: release_year)"""

    return read_query(
        """
        SELECT
            movie_id,
            title,
            release_year,
            director_id,
            rating
        FROM
            movies
        WHERE
            title = ?ease_year, director_id)
    )
            AND release_year = ?
        """,
        (title, release_year)
    )
    
def insert_movie(title: str, release_year: int, director_id: int | None) -> int:
    """Try Insert new movie and return the generated id"""

    return insert_query(
        """
        INSERT INTO
            movies(
                title,
                release_year,
                director_id
            )
        VALUES
            (?,?,?)
        """,
        (title, release_year, director_id)
    )
    
    
def get_movie_by_id(movie_id: int)-> list[tuple] | list:
    """Empty list means movie not found by (param[0]: movie_id)"""
    
    return read_query(
        """
        SELECT
            m.movie_id,
            m.title,
            m.release_year,
            m.rating,
            d.director_id,
            d.director_name
        FROM
            movies m
        LEFT JOIN 
            directors d
            ON d.director_id = m.director_id
        WHERE
            m.movie_id = ?
        """,
        (movie_id, )
    )
    
def search_movies(
    filter_by_title: str | None,
    sort_rating: SortOrder | None
) -> list[tuple]:
    """Return all movies from the database, and
    optinaly filter by title as wildcard, and
    sort by rating(asc/desc) while always putting null ratings last"""

    sql = """
        SELECT
            movie_id,
            title,
            release_year,
            rating
        FROM
            movies
    """
    params = tuple()
    
    if filter_by_title:
        sql += " WHERE title LIKE ?"
        params = (f"%{filter_by_title}%", )
        
    if sort_rating:
        sql += f" ORDER BY rating is NULL, rating {sort_rating}"
        
    return read_query(
        sql, params
    )
    
    
def delete_movie(movie_id: int) -> bool:
    """Returns whether the movie with id(param[0]) was deleted"""
    
    return delete_query(
        """
        DELETE FROM
            movies
        WHERE
            movie_id = ?
        """,
        (movie_id, )
        
    )
    
def update_movie(movie_id: int, changes: dict) -> bool:
    """Returns wheter any rows were affected"""
    
    if not changes:
        return False
    
    set_parts = []
    params = []
    
    # Columns for SET clause
    for column, value in changes.items():
        set_parts.append(f"{column} = ?")
        params.append(value)

    # Last param for WHERE clause
    params.append(movie_id)
    
    set_clause = ", ".join(set_parts)

    return update_query(
        f"""
        UPDATE
            movies
        SET
            {set_clause}
        WHERE
            movie_id = ?
        """,
        tuple(params)
    )
    
def update_movie_rating(
    movie_id: int,
    title: str,
    release_year: int,
    rating: float | None,
    enrichment_status: int
):
    update_query(
        """
        UPDATE
            movies
        SET
            rating = COALESCE(?, rating),
            enrichment_status_id = ?
        WHERE
            movie_id = ? AND
            title = ? AND
            release_year = ?
        """,
        (rating, enrichment_status, movie_id, title, release_year)
        
    )    