from sqlalchemy.orm import Session
from . import models, schemas
from .core.security import get_password_hash, verify_password
from fastapi import HTTPException, status

def create_user(db: Session, user_in: schemas.UserCreate, is_admin: bool = False): #user
    user = models.User(username=user_in.username, email=user_in.email,
    hashed_password=get_password_hash(user_in.password), is_admin=is_admin)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

def create_sweet(db: Session, sweet_in: schemas.SweetCreate, owner_id: int): #sweet
    sweet = models.Sweet(**sweet_in.dict(), owner_id=owner_id)
    db.add(sweet)
    db.commit()
    db.refresh(sweet)
    return sweet

def get_sweet(db: Session, sweet_id: int):
    return db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()


def list_sweets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Sweet).offset(skip).limit(limit).all()

def search_sweets(db: Session, name: str | None = None, category: str | None = None, min_price: float | None = None, max_price: float | None = None):
    q = db.query(models.Sweet)
    if name:
        q = q.filter(models.Sweet.name.ilike(f"%{name}%"))
    if category:
        q = q.filter(models.Sweet.category.ilike(f"%{category}%"))
    if min_price is not None:
        q = q.filter(models.Sweet.price >= min_price)
    if max_price is not None:
        q = q.filter(models.Sweet.price <= max_price)
    return q.all()


def update_sweet(db: Session, sweet: models.Sweet, updates: schemas.SweetUpdate):
    for field, value in updates.dict(exclude_unset=True).items():
        setattr(sweet, field, value)
        db.add(sweet)
        db.commit()
        db.refresh(sweet)
        return sweet
    
def delete_sweet(db: Session, sweet: models.Sweet):
    db.delete(sweet)
    db.commit()
    
def purchase_sweet(db: Session, sweet: models.Sweet, quantity: int = 1):
    if sweet.quantity < quantity:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Insufficient stock')
    sweet.quantity -= quantity
    db.add(sweet)
    db.commit()
    db.refresh(sweet)
    return sweet

def restock_sweet(db: Session, sweet: models.Sweet, quantity: int = 1):
    sweet.quantity += quantity
    db.add(sweet)
    db.commit()
    db.refresh(sweet)
    return sweet