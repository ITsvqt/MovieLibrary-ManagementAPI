from fastapi import APIRouter, status, Depends, BackgroundTasks
from models.models import MovieIn, MovieOutCreated, MovieOutShort, MovieOutFull, MovieUpdate
from core.dependencies import require_admin, authenticate
from services import movies_service
from models.enums import SortOrder


movies_router = APIRouter(prefix="/api/movies", tags=["Movies"])



# -------- -- Endpoints -- --------

@movies_router.post("/",response_model=MovieOutCreated ,status_code=status.HTTP_201_CREATED)
def create_movie(new_movie: MovieIn, background_tasks: BackgroundTasks, _ = Depends(require_admin)):
    created_movie = movies_service.create_movie(new_movie)
    background_tasks.add_task(
        movies_service.lookup_movie_rating,
        created_movie.movie_id,
        created_movie.title,
        created_movie.release_year
    )
    return created_movie
    

@movies_router.get("/", response_model=list[MovieOutShort])
def list_movies(
    name_key: str | None = None,
    sort_rating: SortOrder | None = None,
    _ = Depends(authenticate)
):
    return movies_service.get_all_movies(name_key, sort_rating)


@movies_router.get("/{id}", response_model=MovieOutFull)
def get_movie(id: int, _ = Depends(authenticate)):
    return movies_service.get_movie_by_id(id)


@movies_router.patch("/{id}", response_model=MovieOutFull)
def update_movie(
    id: int,
    update_data: MovieUpdate,
    background_tasks: BackgroundTasks,
    _ = Depends(require_admin)
):
    changes = update_data.get_update_fields()
    
    updated_movie = movies_service.update_movie_by_id(id, changes)
    
    if "title" in changes or "release_year" in changes:
        background_tasks.add_task(
            movies_service.lookup_movie_rating,
            updated_movie.movie_id,
            updated_movie.title,
            updated_movie.release_year
        )

    return updated_movie


@movies_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(id: int, _ = Depends(require_admin)):
    movies_service.delete_movie(id)