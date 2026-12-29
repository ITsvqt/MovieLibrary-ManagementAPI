from data.database import read_query, insert_query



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
            title = ?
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