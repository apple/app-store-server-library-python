# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceRequest import AdvancedCommerceRequest
from .AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from .AdvancedCommerceSubscriptionMigrateDescriptors import AdvancedCommerceSubscriptionMigrateDescriptors
from .AdvancedCommerceSubscriptionMigrateItemV1 import AdvancedCommerceSubscriptionMigrateItemV1
from .AdvancedCommerceSubscriptionMigrateRenewalItem import AdvancedCommerceSubscriptionMigrateRenewalItem
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSubscriptionMigrateRequestV1(AdvancedCommerceRequest):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmigraterequestv1
    """

    requestInfo: AdvancedCommerceRequestInfo = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The metadata to include in server requests.

    https://developer.apple.com/documentation/advancedcommerceapi/requestinfo
    """

    descriptors: AdvancedCommerceSubscriptionMigrateDescriptors = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The description and display name of the subscription to migrate to that you manage.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmigratedescriptors
    """

    items: List[AdvancedCommerceSubscriptionMigrateItemV1] = attr.ib(kw_only=True, validator=HelperValidationUtils.items_validator)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmigrateitemv1
    """

    targetProductId: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A generic product identifier that represents all Advanced Commerce API products to App Store Connect, which you use when you migrate a product.

    https://developer.apple.com/documentation/advancedcommerceapi/targetproductid
    """

    taxCode: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A tax code that applies to a SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/taxcode
    """

    renewalItems: Optional[List[AdvancedCommerceSubscriptionMigrateRenewalItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    The item information that replaces a migrated subscription item when the subscription renews.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmigraterenewalitem
    """

    storefront: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A three-letter code that represents the country or region associated with the App Store storefront.

    https://developer.apple.com/documentation/advancedcommerceapi/storefront
    """
