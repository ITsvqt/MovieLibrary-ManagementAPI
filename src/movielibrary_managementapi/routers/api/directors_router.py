from fastapi import APIRouter, Depends, status
from models.models import DirectorOut, DirectorIn, DirectorWithMoviesOut

from services import directors_service
from core.dependencies import require_admin

directors_router = APIRouter(prefix="/api/directors", tags=["Directors"])



# -------- -- Endpoints -- --------

@directors_router.post("/", response_model=DirectorOut, status_code = status.HTTP_201_CREATED)
def add_director(new_director: DirectorIn, _ = Depends(require_admin)):
    return directors_service.create_director(new_director)    
    

@directors_router.get("/", response_model=list[DirectorOut])
def all_directors(director_name: str | None = None):
    return directors_service.get_all_directors(director_name)


@directors_router.get("/{id}", response_model=DirectorWithMoviesOut)
def get_director_by_id(id: int):
    return directors_service.get_director_with_movies_by_id(id)


