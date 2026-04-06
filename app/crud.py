from sqlalchemy.orm import Session
from . import models

# CATEGORY CRUD
def get_categories(db: Session, skip: int, limit: int):
    return db.query(models.Category).offset(skip).limit(limit).all()

def create_category(db: Session, category):
    db_category = models.Category(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_category(db: Session, id: int):
    return db.query(models.Category).filter(models.Category.id == id).first()

def update_category(db: Session, id: int, category):
    db_category = get_category(db, id)
    db_category.name = category.name
    db.commit()
    return db_category

def delete_category(db: Session, id: int):
    db_category = get_category(db, id)
    db.delete(db_category)
    db.commit()


# PRODUCT CRUD
def get_products(db: Session, skip: int, limit: int):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_product(db: Session, product):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, id: int):
    return db.query(models.Product).filter(models.Product.id == id).first()

def update_product(db: Session, id: int, product):
    db_product = get_product(db, id)
    db_product.name = product.name
    db_product.price = product.price
    db_product.category_id = product.category_id
    db.commit()
    return db_product

def delete_product(db: Session, id: int):
    db_product = get_product(db, id)
    db.delete(db_product)
    db.commit()