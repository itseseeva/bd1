from decimal import Decimal


from datetime import datetime


from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, DateTime, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Category(Base):
    __tablename__ = "categories"
    id = Column[int](Integer, primary_key=True, index=True, autoincrement=True)
    name = Column[str](String(255), nullable=False)
    parent_id = Column[int](Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=True)
    created_at = Column[datetime](DateTime(timezone=True), server_default=func.now())
    updated_at = Column[datetime](DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    parent = relationship("Category", remote_side=[id], backref="children")
    nomenclature_items = relationship("Nomenclature", back_populates="category")


class Nomenclature(Base):
    __tablename__ = "nomenclature"  
    id = Column[int](Integer, primary_key=True, index=True)
    name = Column[str](String(255), nullable=False)
    quantity = Column[int](Integer, nullable=False, default=0)
    price = Column[Decimal](Numeric[Decimal](10, 2), nullable=False)
    category_id = Column[int](Integer, ForeignKey("categories.id", ondelete="SET NULL"), nullable=True)
    created_at = Column[datetime](DateTime(timezone=True), server_default=func.now())
    updated_at = Column[datetime](DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    __table_args__ = (
        CheckConstraint('quantity >= 0', name='check_quantity_positive'),
        CheckConstraint('price >= 0', name='check_price_positive'),
    )
    category = relationship("Category", back_populates="nomenclature_items")
    order_items = relationship("OrderItem", back_populates="nomenclature")


class Client(Base):
    __tablename__ = "clients"
    id = Column[int](Integer, primary_key=True, index=True)
    name = Column[str](String(255), nullable=False)
    address = Column[str](String, nullable=True)
    created_at = Column[datetime](DateTime(timezone=True), server_default=func.now())
    updated_at = Column[datetime](DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    orders = relationship("Order", back_populates="client")


class Order(Base):
    __tablename__ = "orders"
    id = Column[int](Integer, primary_key=True, index=True)
    client_id = Column[int](Integer, ForeignKey("clients.id", ondelete="CASCADE"), nullable=False)
    order_date = Column[datetime](DateTime(timezone=True), server_default=func.now())
    status = Column[str](String(50), default="pending")
    created_at = Column[datetime](DateTime(timezone=True), server_default=func.now())
    updated_at = Column[datetime](DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    client = relationship("Client", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column[int](Integer, primary_key=True, index=True)
    order_id = Column[int](Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    nomenclature_id = Column[int](Integer, ForeignKey("nomenclature.id", ondelete="CASCADE"), nullable=False)
    quantity = Column[int](Integer, nullable=False)
    price = Column[Decimal](Numeric(10, 2), nullable=False)
    created_at = Column[datetime](DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    __table_args__ = (
        CheckConstraint('quantity > 0', name='check_item_quantity_positive'),
        CheckConstraint('price >= 0', name='check_item_price_positive'),
        UniqueConstraint('order_id', 'nomenclature_id', name='unique_order_nomenclature'),
    )
    order = relationship("Order", back_populates="order_items")
    nomenclature = relationship("Nomenclature", back_populates="order_items")

