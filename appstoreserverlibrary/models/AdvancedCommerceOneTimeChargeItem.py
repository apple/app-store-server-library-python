# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceItem import AbstractAdvancedCommerceItem
from .AdvancedCommercePartner import AdvancedCommercePartner
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceOneTimeChargeItem(AbstractAdvancedCommerceItem):
    """
    The details of a one-time charge product, including its display name, price, SKU, and metadata.

    https://developer.apple.com/documentation/advancedcommerceapi/onetimechargeitem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    description: str = attr.ib(kw_only=True, validator=HelperValidationUtils.description_validator)
    """
    A description of the product that doesn’t display to customers.

    https://developer.apple.com/documentation/advancedcommerceapi/description
    """

    displayName: str = attr.ib(kw_only=True, validator=HelperValidationUtils.display_name_validator)
    """
    The product name, suitable for display to customers.

    https://developer.apple.com/documentation/advancedcommerceapi/displayname
    """

    price: int = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The price, in milliunits of the currency, of the one-time charge product.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    taxCode: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The tax code for the item.

    https://developer.apple.com/documentation/advancedcommerceapi/taxcode
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """
