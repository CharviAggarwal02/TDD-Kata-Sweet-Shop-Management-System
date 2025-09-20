from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import models, crud, schemas
from .deps import get_db, get_current_user, get_admin_user

router = APIRouter()


@router.post("/sweets/{sweet_id}/purchase", response_model=schemas.SweetOut)
def purchase_sweet(
    sweet_id: int,
    quantity: int = 1,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user),
):
    """
    Purchase a sweet. Decreases quantity by 'quantity'.
    Any authenticated user can purchase.
    """
    sweet = crud.get_sweet(db, sweet_id)
    if not sweet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sweet not found")

    if sweet.quantity < quantity:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")

    sweet.quantity -= quantity
    db.commit()
    db.refresh(sweet)
    return sweet


@router.post("/sweets/{sweet_id}/restock", response_model=schemas.SweetOut)
def restock_sweet(
    sweet_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_admin_user),
):
    """
    Restock a sweet by increasing its quantity.
    Admin-only.
    """
    if quantity <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Quantity must be positive")

    sweet = crud.get_sweet(db, sweet_id)
    if not sweet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sweet not found")

    sweet.quantity += quantity
    db.commit()
    db.refresh(sweet)
    return sweet
