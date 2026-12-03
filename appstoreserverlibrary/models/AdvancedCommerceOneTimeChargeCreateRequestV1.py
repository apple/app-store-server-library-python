# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .AbstractAdvancedCommerceInAppRequest import AbstractAdvancedCommerceInAppRequest
from .AdvancedCommerceOneTimeChargeItemV1 import AdvancedCommerceOneTimeChargeItemV1
from .AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceOneTimeChargeCreateRequestV1(AbstractAdvancedCommerceInAppRequest):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/onetimechargecreaterequestv1
    """

    requestInfo: AdvancedCommerceRequestInfo = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The metadata to include in server requests.

    https://developer.apple.com/documentation/advancedcommerceapi/requestinfo
    """

    operation: str = attr.ib(init=False, default="CREATE_ONE_TIME_CHARGE", on_setattr=attr.setters.frozen)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/onetimechargecreaterequestv1
    """

    version: str = attr.ib(init=False, default="1", on_setattr=attr.setters.frozen)
    """
    A number that represents the version of the data structure or Advanced Commerce API.

    https://developer.apple.com/documentation/advancedcommerceapi/versionv1
    """

    currency: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The three-letter ISO 4217 currency code for the price of a product.

    https://developer.apple.com/documentation/advancedcommerceapi/currency
    """

    item: AdvancedCommerceOneTimeChargeItemV1 = attr.ib(kw_only=True, validator=validate_not_none)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/onetimechargeitemv1
    """

    taxCode: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A tax code that applies to a SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/taxcode
    """

    storefront: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A three-letter code that represents the country or region associated with the App Store storefront.

    https://developer.apple.com/documentation/advancedcommerceapi/storefront
    """
