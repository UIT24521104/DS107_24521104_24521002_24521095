from datetime import date, datetime

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class Product(Base):
    __tablename__ = "products"

    product_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    flag: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    cb_option: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    is_set_bo: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_ao: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_quan: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    for_men: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    for_women: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_unisex: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    mat_cotton: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    mat_lua_kate: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    mat_dui: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    style_form_rong: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    style_ke_caro: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    has_freesize: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now, server_default=func.now()
    )

    events: Mapped[list["ProductEvent"]] = relationship(
        "ProductEvent", back_populates="product", cascade="all, delete-orphan"
    )


class ProductEvent(Base):
    __tablename__ = "product_events"

    event_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("products.product_id"), nullable=False, index=True
    )
    timestamp: Mapped[date] = mapped_column(Date, nullable=False)

    historical_sold: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    liked_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    cmt_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    stock: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    rating_star: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    rating_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    one_rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    two_rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    three_rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    four_rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    five_rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.now()
    )

    product: Mapped["Product"] = relationship("Product", back_populates="events")
