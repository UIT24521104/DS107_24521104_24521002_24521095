from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str
    price: float
    flag: int = 0
    cb_option: int = 0
    is_set_bo: int = 0
    is_ao: int = 0
    is_quan: int = 0
    for_men: int = 0
    for_women: int = 0
    is_unisex: int = 0
    mat_cotton: int = 0
    mat_lua_kate: int = 0
    mat_dui: int = 0
    style_form_rong: int = 0
    style_ke_caro: int = 0
    has_freesize: int = 0


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    name: str
    price: float
    flag: int
    cb_option: int
    is_set_bo: int
    is_ao: int
    is_quan: int
    for_men: int
    for_women: int
    is_unisex: int
    mat_cotton: int
    mat_lua_kate: int
    mat_dui: int
    style_form_rong: int
    style_ke_caro: int
    has_freesize: int
    created_at: datetime


class ProductCreateResponse(BaseModel):
    product_id: int
