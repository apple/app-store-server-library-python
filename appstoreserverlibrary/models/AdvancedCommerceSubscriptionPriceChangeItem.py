# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceBaseItem import AbstractAdvancedCommerceBaseItem
from .AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from .HelperValidationUtils import HelperValidationUtils

@define
class AdvancedCommerceSubscriptionPriceChangeItem(AbstractAdvancedCommerceBaseItem):
    """
    The data your app provides to change a subscription price.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionpricechangeitem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    price: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The new price of the item.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    seatPriceTiers: Optional[List[AdvancedCommerceSeatPriceTier]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.and_(HelperValidationUtils.items_validator, attr.validators.max_len(5))))
    """
    The new volume price tiers for an item that a customer buys as a multiseat purchase, from the most expensive tier to the least expensive.

    https://developer.apple.com/documentation/advancedcommerceapi/seatpricetier
    """
