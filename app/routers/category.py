from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas, database

router = APIRouter(prefix="/api/categories")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_categories(page: int = 1, db: Session = Depends(get_db)):
    limit = 5
    skip = (page - 1) * limit
    return crud.get_categories(db, skip, limit)

@router.post("/")
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, category)

@router.get("/{id}")
def get_category(id: int, db: Session = Depends(get_db)):
    return crud.get_category(db, id)

@router.put("/{id}")
def update_category(id: int, category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.update_category(db, id, category)

@router.delete("/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    return crud.delete_category(db, id)