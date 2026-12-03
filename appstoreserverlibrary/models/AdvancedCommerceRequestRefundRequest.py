# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .AdvancedCommerceRefundItem import AdvancedCommerceRefundItem
from .AdvancedCommerceRequest import AdvancedCommerceRequest
from .AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceRequestRefundRequest(AdvancedCommerceRequest):
    """
    The request body for requesting a refund for a transaction.

    https://developer.apple.com/documentation/advancedcommerceapi/requestrefundrequest
    """

    requestInfo: AdvancedCommerceRequestInfo = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The metadata to include in server requests.

    https://developer.apple.com/documentation/advancedcommerceapi/requestinfo
    """

    refundItem: AdvancedCommerceRefundItem = attr.ib(kw_only=True, validator=validate_not_none)
    """
    Information about the item to refund, such as its SKU, the type of refund, and whether to revoke entitlement.

    https://developer.apple.com/documentation/advancedcommerceapi/refunditem
    """

    currency: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The currency of the transaction.

    https://developer.apple.com/documentation/advancedcommerceapi/currency
    """

    refundRiskingPreference: Optional[bool] = attr.ib(default=None, kw_only=True)
    """
    A Boolean value that indicates whether the App Store asks you for consumption data to help inform the refund decision.

    https://developer.apple.com/documentation/advancedcommerceapi/refundriskingpreference
    """

    storefront: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A three-letter code that represents the country or region associated with the App Store storefront.

    https://developer.apple.com/documentation/advancedcommerceapi/storefront
    """
