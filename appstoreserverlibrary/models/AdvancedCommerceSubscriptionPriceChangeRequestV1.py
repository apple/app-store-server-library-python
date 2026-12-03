# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceRequest import AdvancedCommerceRequest
from .AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from .AdvancedCommerceSubscriptionPriceChangeItemV1 import AdvancedCommerceSubscriptionPriceChangeItemV1
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSubscriptionPriceChangeRequestV1(AdvancedCommerceRequest):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionpricechangerequestv1
    """

    requestInfo: AdvancedCommerceRequestInfo = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The metadata to include in server requests.

    https://developer.apple.com/documentation/advancedcommerceapi/requestinfo
    """

    items: List[AdvancedCommerceSubscriptionPriceChangeItemV1] = attr.ib(kw_only=True, validator=HelperValidationUtils.items_validator)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionpricechangeitemv1
    """

    currency: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The three-letter ISO 4217 currency code for the price of a product.

    https://developer.apple.com/documentation/advancedcommerceapi/currency
    """

    storefront: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A three-letter code that represents the country or region associated with the App Store storefront.

    https://developer.apple.com/documentation/advancedcommerceapi/storefront
    """
