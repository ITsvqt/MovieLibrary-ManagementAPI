from fastapi import APIRouter, status, Depends
from models.models import MovieIn, MovieOutShort, MovieOutFull, MovieUpdate
from core.dependencies import require_admin, authenticate
from services import movies_service
from models.enums import SortOrder


movies_router = APIRouter(prefix="/api/movies", tags=["Movies"])



# -------- -- Endpoints -- --------

@movies_router.post("/", status_code=status.HTTP_201_CREATED)
def create_movie(new_movie: MovieIn, _ = Depends(require_admin)):
    return movies_service.create_movie(new_movie)
    

@movies_router.get("/", response_model=list[MovieOutShort])
def list_movies(
    name_key: str | None = None,
    sort_rating: SortOrder | None = None,
    _ = Depends(authenticate)):
    return movies_service.get_all_movies(name_key, sort_rating)


@movies_router.get("/{id}", response_model=MovieOutFull)
def get_movie(id: int, _ = Depends(authenticate)):
    return movies_service.get_movie_by_id(id)


@movies_router.patch("/{id}", response_model=MovieOutFull)
def update_movie(id: int, update_data: MovieUpdate, _ = Depends(require_admin)):
    return movies_service.update_movie_by_id(id, update_data)


@movies_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(id: int, _ = Depends(require_admin)):
    movies_service.delete_movie(id)