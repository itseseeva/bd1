from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db, engine, Base
from app.models import Order, OrderItem, Nomenclature
from app.schemas import AddItemToOrderRequest, AddItemToOrderResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Order Management API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/orders/{order_id}/items", response_model=AddItemToOrderResponse)
async def add_item_to_order(
    order_id: int,
    request: AddItemToOrderRequest,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=404, detail=f"Заказ с ID {order_id} не найден"
        )

    nom = db.query(Nomenclature).filter(
        Nomenclature.id == request.nomenclature_id
    ).first()
    if not nom:
        raise HTTPException(
            status_code=404,
            detail=f"Товар с ID {request.nomenclature_id} не найден"
        )

    item = db.query(OrderItem).filter(
        OrderItem.order_id == order_id,
        OrderItem.nomenclature_id == request.nomenclature_id
    ).first()

    if item:
        new_qty = item.quantity + request.quantity
        if nom.quantity < new_qty:
            raise HTTPException(
                status_code=400,
                detail=f"Недостаточно товара. "
                       f"Доступно: {nom.quantity}, требуется: {new_qty}"
            )
        item.quantity = new_qty
        item.updated_at = datetime.now()
        db.commit()
        db.refresh(item)
        return AddItemToOrderResponse(
            success=True,
            message="Количество увеличено",
            order_item_id=item.id,
            order_id=order_id,
            nomenclature_id=request.nomenclature_id,
            total_quantity=item.quantity,
            price=item.price
        )
    else:
        if nom.quantity < request.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Недостаточно товара. "
                       f"Доступно: {nom.quantity}, "
                       f"запрошено: {request.quantity}"
            )
        new_item = OrderItem(
            order_id=order_id,
            nomenclature_id=request.nomenclature_id,
            quantity=request.quantity,
            price=nom.price
        )
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return AddItemToOrderResponse(
            success=True,
            message="Товар добавлен в заказ",
            order_item_id=new_item.id,
            order_id=order_id,
            nomenclature_id=request.nomenclature_id,
            total_quantity=new_item.quantity,
            price=new_item.price
        )
