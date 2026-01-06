# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Myst33d <myst33d@gmail.com>

import httpx
from dataclasses import dataclass
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from typing import Generic, TypeVar, Optional


@dataclass
class ProductDataRequest:
    product_id: int
    sku_id: Optional[int]

    def to_query(self) -> httpx.QueryParams:
        data = {
            "productId": str(self.product_id),
        }
        if self.sku_id:
            data.update({"sku_id": str(self.sku_id)})
        return httpx.QueryParams(data)


T = TypeVar("T")


class Response(BaseModel, Generic[T]):
    data: T


class PriceVariation(BaseModel):
    value: int


class Price(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel)

    max_activity_amount: PriceVariation


class ProductData(BaseModel):
    id: int
    name: str
    price: Price
