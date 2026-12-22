from fastapi import APIRouter, status


movies_router = APIRouter(prefix="/api/movies")


@movies_router.post("")
def create_movie():
    pass

@movies_router.get("")
def list_movies():
    pass

@movies_router.get("/{id}")
def get_movie():
    pass

@movies_router.patch("{id}")
def update_movie():
    pass

@movies_router.delete("{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie():
    pass