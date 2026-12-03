# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

@define
class MultiSeatPriceTier:
    """
    A price per seat, and the number of seats at that price, in a subscription that a customer buys as a multiseat purchase.

    https://developer.apple.com/documentation/appstoreserverapi/multiseatpricetier
    """

    price: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The price per seat, in milliunits of the currency, for this tier.

    https://developer.apple.com/documentation/appstoreserverapi/tierprice
    """

    quantity: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The number of seats at this tier’s price.

    https://developer.apple.com/documentation/appstoreserverapi/tierquantity
    """
