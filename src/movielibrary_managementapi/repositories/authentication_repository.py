
from data.database import read_query

def get_user_by_username(username: str) -> tuple | None:
    """Returns (user_id, username, password_hash, user_role)\n
        or None if NOT found."""
    
    user_row = read_query(
        """
        SELECT
            u.user_id,
            u.username,
            u.password_hash,
            u_r.role
        FROM
            users u
        JOIN
            user_roles u_r on u.role_id = u_r.role_id
        WHERE username = ?
        """, 
        (username, )
    )
    
    if not user_row or not user_row[0]: # No result
        return None
    
    return user_row[0]