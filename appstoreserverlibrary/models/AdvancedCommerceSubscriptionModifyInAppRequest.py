# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceInAppRequest import AbstractAdvancedCommerceInAppRequest
from .AdvancedCommerceEffective import AdvancedCommerceEffective
from .AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from .AdvancedCommerceSubscriptionModifyChangeItem import AdvancedCommerceSubscriptionModifyChangeItem
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSubscriptionModifyInAppRequest(AbstractAdvancedCommerceInAppRequest):
    """
    The request data your app provides to make changes to an auto-renewable subscription.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmodifyinapprequest
    """

    requestInfo: AdvancedCommerceRequestInfo = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The metadata to include in server requests.

    https://developer.apple.com/documentation/advancedcommerceapi/requestinfo
    """

    operation: str = attr.ib(init=False, default="MODIFY_SUBSCRIPTION", on_setattr=attr.setters.frozen)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmodifyinapprequest
    """

    version: str = attr.ib(init=False, default="2", on_setattr=attr.setters.frozen)
    """
    A number that represents the version of the data structure or Advanced Commerce API.

    https://developer.apple.com/documentation/advancedcommerceapi/version
    """

    changeItems: List[AdvancedCommerceSubscriptionModifyChangeItem] = attr.ib(kw_only=True, validator=HelperValidationUtils.items_validator)
    """
    The data your app provides to change an item of an auto-renewable subscription.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmodifychangeitem
    """

    currency: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The three-letter ISO 4217 currency code for the price of a product.

    https://developer.apple.com/documentation/advancedcommerceapi/currency
    """

    effective: AdvancedCommerceEffective = AdvancedCommerceEffective.create_main_attr('rawEffective', raw_required=True, kw_only=True)
    """
    A string value that indicates when a requested change to an auto-renewable subscription goes into effect.

    https://developer.apple.com/documentation/advancedcommerceapi/effective
    """

    rawEffective: str = AdvancedCommerceEffective.create_raw_attr('effective', required=True)
    """
    See effective
    """

    transactionId: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A unique identifier that the App Store generates for a transaction.

    https://developer.apple.com/documentation/advancedcommerceapi/transactionid
    """

    displayName: Optional[str] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.display_name_validator))
    """
    A string with a product name that you can localize and is suitable for display to customers.

    https://developer.apple.com/documentation/advancedcommerceapi/displayname
    """

    storefront: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A three-letter code that represents the country or region associated with the App Store storefront.

    https://developer.apple.com/documentation/advancedcommerceapi/storefront
    """
