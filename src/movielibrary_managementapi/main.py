
# TODO:
"""
    database 
    crud operations
    
Create a new movie.
Fetch all movies (filter by name, sort by rating).
Fetch a specific movie.
Update movie data.
Delete a movie.

"""
from data import database

print(database.read_query("SELECT 1"))