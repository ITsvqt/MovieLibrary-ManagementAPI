from fastapi import APIRouter, status, Depends
from models.models import MovieIn, MovieOutShort, MovieOutFull
from core.dependencies import require_admin, authenticate
from services import movies_service


movies_router = APIRouter(prefix="/api/movies")



# -------- -- Endpoints -- --------

@movies_router.post("/", status_code=status.HTTP_201_CREATED)
def create_movie(new_movie: MovieIn, _ = Depends(require_admin)):
    return movies_service.create_movie(new_movie)
    

@movies_router.get("/")
def list_movies(_ = Depends(authenticate)):
    pass


@movies_router.get("/{id}")
def get_movie(_ = Depends(authenticate)):
    pass


@movies_router.patch("{id}")
def update_movie(_ = Depends(require_admin)):
    pass


@movies_router.delete("{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(_ = Depends(require_admin)):
    pass