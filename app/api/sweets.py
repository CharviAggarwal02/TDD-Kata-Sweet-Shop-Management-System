from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud, models
from .deps import get_db, get_current_user, get_admin_user

router = APIRouter()


@router.post("", response_model=schemas.SweetOut, status_code=status.HTTP_201_CREATED)
def create_sweet(
    sweet_in: schemas.SweetCreate,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user),
):
    """
    Create a new sweet. Any authenticated user can create sweets.
    """
    # optionally ensure unique name (crud.create_sweet will raise DB error on uniqueness, but we can check earlier)
    existing = db.query(models.Sweet).filter(models.Sweet.name == sweet_in.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Sweet with this name already exists")

    sweet = crud.create_sweet(db, sweet_in, owner_id=user.id)
    return sweet


@router.get("", response_model=List[schemas.SweetOut])
def list_sweets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    List sweets (pagination via skip/limit).
    """
    sweets = crud.list_sweets(db, skip=skip, limit=limit)
    return sweets


@router.get("/search", response_model=List[schemas.SweetOut])
def search_sweets(
    name: Optional[str] = None,
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db),
):
    """
    Search sweets by name (substring), category (substring), and/or price range.
    All query params are optional; if none provided, returns all sweets.
    """
    # Validate price range
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="min_price cannot be greater than max_price")

    results = crud.search_sweets(db, name=name, category=category, min_price=min_price, max_price=max_price)
    return results


@router.get("/{sweet_id}", response_model=schemas.SweetOut)
def get_sweet(sweet_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a single sweet by id.
    """
    sweet = crud.get_sweet(db, sweet_id)
    if not sweet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sweet not found")
    return sweet


@router.put("/{sweet_id}", response_model=schemas.SweetOut)
def update_sweet(
    sweet_id: int,
    updates: schemas.SweetUpdate,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user),
):
    """
    Update sweet details. Only the owner or an admin can update.
    """
    sweet = crud.get_sweet(db, sweet_id)
    if not sweet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sweet not found")

    # Only the owner or an admin can update
    if sweet.owner_id != user.id and not user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this sweet")

    # If name is being updated, ensure uniqueness
    updates_dict = updates.dict(exclude_unset=True)
    new_name = updates_dict.get("name")
    if new_name and new_name != sweet.name:
        conflict = db.query(models.Sweet).filter(models.Sweet.name == new_name).first()
        if conflict:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Another sweet with this name already exists")

    updated = crud.update_sweet(db, sweet, updates)
    return updated


@router.delete("/{sweet_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_admin_user),
):
    """
    Delete a sweet. Admin-only.
    """
    sweet = crud.get_sweet(db, sweet_id)
    if not sweet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sweet not found")

    crud.delete_sweet(db, sweet)
    return None
