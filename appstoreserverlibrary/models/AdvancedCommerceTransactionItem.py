# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceBundleItem import AdvancedCommerceBundleItem
from .AdvancedCommerceOffer import AdvancedCommerceOffer
from .AdvancedCommercePartner import AdvancedCommercePartner
from .AdvancedCommerceRefund import AdvancedCommerceRefund
from .AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceTransactionItem:
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercetransactionitem
    """

    SKU: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercesku
    """

    bundleItem: Optional[AdvancedCommerceBundleItem] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercebundleitem
    """

    description: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercedescription
    """

    displayName: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercedisplayname
    """

    offer: Optional[AdvancedCommerceOffer] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommerceoffer
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercepartners
    """

    price: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommerceprice
    """

    refunds: Optional[List[AdvancedCommerceRefund]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    https://developer.apple.com/documentation/appstoreserverapi/advancedcommercerefunds
    """

    revocationDate: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.

    https://developer.apple.com/documentation/appstoreserverapi/revocationdate
    """

    seatPriceTiers: Optional[List[AdvancedCommerceSeatPriceTier]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.and_(attr.validators.deep_iterable(validate_not_none), attr.validators.max_len(5))))
    """
    The price tiers that your app provides for the seats of an Advanced Commerce subscription item.

    https://developer.apple.com/documentation/appstoreserverapi/advancedcommerceseatpricetiers
    """
