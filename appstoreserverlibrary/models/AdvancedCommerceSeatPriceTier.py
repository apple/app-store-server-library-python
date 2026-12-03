# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSeatPriceTier:
    """
    A volume price tier for a subscription item that a customer buys as a multiseat purchase.

    https://developer.apple.com/documentation/appstoreserverapi/advancedcommerceseatpricetier
    https://developer.apple.com/documentation/advancedcommerceapi/seatpricetier
    """

    price: int = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The price per seat for the tier, in milliunits of the currency.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    maximumSeatQuantity: Optional[int] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.ge(1)))
    """
    The number of seats in the tier.

    https://developer.apple.com/documentation/advancedcommerceapi/seatpricetier
    """
