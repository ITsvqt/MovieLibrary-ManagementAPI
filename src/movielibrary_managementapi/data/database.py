import logging
from contextlib import contextmanager
from collections.abc import Iterator

from mariadb import connect, Error
from mariadb.connections import Connection

from core.config import settings
from core.exceptions import (
    UniqueConstraintError,
    ForeignKeyConstraintError,
    DatabaseError,
    DatabaseUnavailableError
)

logger = logging.getLogger(__name__)

@contextmanager
def _get_connection() -> Iterator[Connection]:
    """Why a context manager: every query opens, closes and handles
    errors the same way, so it's written once here.

    What `yield` does: hands the connection to the caller's `with`
    block and pauses. When the block ends or fails, we resume here
    to close it and turn any database error into an app error.
    """

    try:
        with connect(
        user=     settings.db_user,
        password= settings.db_password.get_secret_value(),
        host=     settings.db_host,
        port=     settings.db_port,
        database= settings.db_name
        ) as conn:
            yield conn
    except Error as e:
        if e.errno == 1062:
            raise UniqueConstraintError() from e
        if e.errno == 1452:
            raise ForeignKeyConstraintError() from e
        if e.errno in (2002, 2003, 2006, 2013):
            raise DatabaseUnavailableError() from e
        
        # The logger line prints the full details of an unexpected database error to your terminal,
        # while the client only gets a general 500 message.
        logger.exception("Database error")
        raise DatabaseError() from e



def read_query(sql: str, sql_params=()) -> list[tuple] | list:
    """Returns list[tuple] where the tuple is 1 database row, or
    empty list for empty result"""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, sql_params)

        return list(cursor)

def insert_query(sql: str, sql_params=()) -> int:
    """Returns the generated_id"""
    with _get_connection() as conn:
        cursor=conn.cursor()
        cursor.execute(sql, sql_params)
        conn.commit()

        return cursor.lastrowid

def update_query(sql:str, sql_params=()) -> bool:
    """Returns if any rows were updated"""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, sql_params)
        changed = cursor.rowcount > 0 #read before commit
        conn.commit()

        return changed

def delete_query(sql: str, sql_params=()) -> bool:
    """Returns if any rows were deleted"""
    with _get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(sql, sql_params)
        deleted = cursor.rowcount > 0 #read before commit
        conn.commit()

        return deleted