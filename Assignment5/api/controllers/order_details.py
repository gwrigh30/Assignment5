# controllers/order_details.py
from sqlalchemy.orm import Session
from ..models import models, schemas

def create(db: Session, order_detail: schemas.OrderDetailCreate):
    db_order_detail = models.OrderDetail(
        order_id=order_detail.order_id,
        sandwich_id=order_detail.sandwich_id,
        quantity=order_detail.quantity
    )
    db.add(db_order_detail)
    db.commit()
    db.refresh(db_order_detail)
    return db_order_detail

def read_all(db: Session):
    return db.query(models.OrderDetail).all()

def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()

def read_by_order(db: Session, order_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.order_id == order_id).all()

def read_by_sandwich(db: Session, sandwich_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.sandwich_id == sandwich_id).all()

def update(db: Session, order_detail_id: int, order_detail: schemas.OrderDetailUpdate):
    db_order_detail = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()
    if db_order_detail:
        update_data = order_detail.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_order_detail, key, value)
        db.commit()
        db.refresh(db_order_detail)
    return db_order_detail

def delete(db: Session, order_detail_id: int):
    db_order_detail = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()
    if db_order_detail:
        db.delete(db_order_detail)
        db.commit()
    return db_order_detail