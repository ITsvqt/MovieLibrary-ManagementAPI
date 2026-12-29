
#TODO: add exception handlers ( if 1 in exceptions, if more in new exception_handlers.py)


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
# from data import database

# print(database.read_query("SELECT 1"))

import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from data.database import read_query
from core.exceptions import register_api_exception_handlers
RELOAD_SERVER = True
DEBUG = False

from routers.api.authentication_router import authentication_router
from routers.api.directors_router import directors_router
from routers.api.movies_router import movies_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    read_query("SELECT 1")   # check database connection before start up
    yield                # the app handles requests here
    # print("stopping")    # runs when the app stops


app = FastAPI(lifespan=lifespan)
app.add_api_route("/",lambda: {"message":"Movie Library API"}, methods = ["GET"], name="homepage", summary="Homepage", tags=["General"])
app.include_router(authentication_router)
app.include_router(directors_router)
app.include_router(movies_router)
register_api_exception_handlers(app)



if __name__ == "__main__":
    
    # if DEBUG:
    #     debugpy.listen(("127.0.0.1", 5678))
    #     debugpy.wait_for_client()
        
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=RELOAD_SERVER)