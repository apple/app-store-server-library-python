# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceItem import AbstractAdvancedCommerceItem
from .AdvancedCommercePartner import AdvancedCommercePartner
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceOneTimeChargeItemV1(AbstractAdvancedCommerceItem):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/onetimechargeitemv1
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    description: str = attr.ib(kw_only=True, validator=HelperValidationUtils.description_validator)
    """
    A string you provide that describes a SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/description
    """

    displayName: str = attr.ib(kw_only=True, validator=HelperValidationUtils.display_name_validator)
    """
    A string with a product name that you can localize and is suitable for display to customers.

    https://developer.apple.com/documentation/advancedcommerceapi/displayname
    """

    price: int = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A price, in milliunits of a currency, for an Advanced Commerce API SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """
