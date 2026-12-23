from fastapi import APIRouter, status
from models.models import DirectorOut, DirectorIn

directors_router = APIRouter(prefix="/api/directors")


@directors_router.post("", response_model=DirectorOut)
def create_director(new_director: DirectorIn):
    pass
    
    


@directors_router.get()
def all_directors():
    pass


@directors_router.get("/{id}")
def get_director(id: int):
    pass


