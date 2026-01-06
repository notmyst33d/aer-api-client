# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Myst33d <myst33d@gmail.com>

import httpx

from .data import ProductDataRequest, Response, ProductData


class CaptchaException(Exception):
    pass


class APIException(Exception):
    pass


class Client:
    def __init__(self, base_url: str = "https://aliexpress.ru"):
        self._client = httpx.AsyncClient(
            base_url=base_url, timeout=httpx.Timeout(10.0, read=None)
        )

    async def get_product_data(self, req: ProductDataRequest) -> Response[ProductData]:
        response = await self._client.get(
            "/aer-jsonapi/v1/bx/pdp/web/productData",
            params=req.to_query(),
        )
        if response.headers.get("bxpunish"):
            raise CaptchaException(
                "this library doesnt handle captcha, use alternative endpoint with aer-api-proxy"
            )
        content_type = response.headers.get("Content-Type", "application/json")
        if content_type == "application/json":
            data = response.json()
            if message := data.get("aer_api_proxy_message"):
                raise APIException("api error: " + message)
            return Response[ProductData].model_validate(data)
        else:
            raise APIException("unknown content type: " + content_type)
