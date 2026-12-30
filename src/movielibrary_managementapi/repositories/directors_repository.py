
from data.database import insert_query, read_query


def get_director_by_name(director_name: str) -> list[tuple] | list:
    """Empty list means director not found by (param[0]: director_name)"""
    return read_query(
        """
        SELECT
            director_id,
            director_name
        FROM 
            directors
        WHERE
            director_name = ?
        """,
        (director_name, )
    )

def insert_director(director_name: str) -> int:
    """Try Insert new director and return the generated id."""
    
    return insert_query(
        """
        INSERT INTO
            directors(
                director_name
            )
        VALUES
            (?)
        
        """,
        (director_name,)
    )
    
    
def search_directors(filter_by_name: str | None) -> list[tuple]:
    
    sql = """
        SELECT
            director_id,
            director_name
        FROM
            directors
    """
    params = tuple()
    
    if filter_by_name:
        sql += " WHERE director_name LIKE ? "
        params = (f"%{filter_by_name}%", )
    
    sql += "ORDER BY director_name"
    return read_query(
        sql, params
    )
    

def get_director_with_movies(id: int) -> list[tuple] | None:
    
    return read_query( 
    """
    SELECT
        d.director_id,
        d.director_name,
        m.movie_id,
        m.title,
        m.release_year,
        m.rating
    FROM 
        directors d
    LEFT JOIN 
        movies m ON m.director_id = d.director_id
    WHERE
        d.director_id = ?
    ORDER BY
        m.rating DESC
    """,
    (id, )
    )