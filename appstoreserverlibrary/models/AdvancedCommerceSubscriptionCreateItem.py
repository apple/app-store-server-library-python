# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceItem import AbstractAdvancedCommerceItem
from .AdvancedCommerceBundleItem import AdvancedCommerceBundleItem
from .AdvancedCommerceOffer import AdvancedCommerceOffer
from .AdvancedCommercePartner import AdvancedCommercePartner
from .AdvancedCommercePeriod import AdvancedCommercePeriod
from .AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSubscriptionCreateItem(AbstractAdvancedCommerceItem):
    """
    The data that describes a subscription item.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptioncreateitem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The item’s product identifier, which you define.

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

    bundleItems: Optional[List[AdvancedCommerceBundleItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitem
    """

    finalQuantity: Optional[int] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.ge(1)))
    """
    The number of seats for an item that a customer buys as a multiseat purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/finalquantity
    """

    isUnbundleable: Optional[bool] = attr.ib(default=None, kw_only=True)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptioncreateitem
    """

    offer: Optional[AdvancedCommerceOffer] = attr.ib(default=None, kw_only=True)
    """
    A discount offer for an auto-renewable subscription.

    https://developer.apple.com/documentation/advancedcommerceapi/offer
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """

    period: Optional[AdvancedCommercePeriod] = AdvancedCommercePeriod.create_main_attr('rawPeriod', kw_only=True)
    """
    The renewal period of the item.

    https://developer.apple.com/documentation/advancedcommerceapi/period
    """

    rawPeriod: Optional[str] = AdvancedCommercePeriod.create_raw_attr('period')
    """
    See period
    """

    previousTransactionId: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    A unique identifier that the App Store generates for a transaction.

    https://developer.apple.com/documentation/advancedcommerceapi/transactionid
    """

    price: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The price of the item.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    seatPriceTiers: Optional[List[AdvancedCommerceSeatPriceTier]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.and_(attr.validators.deep_iterable(validate_not_none), attr.validators.and_(attr.validators.min_len(1), attr.validators.max_len(5)))))
    """
    The volume price tiers for an item that a customer buys as a multiseat purchase, from the most expensive tier to the least expensive.

    https://developer.apple.com/documentation/advancedcommerceapi/seatpricetier
    """

    taxCode: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The tax code for the item.

    https://developer.apple.com/documentation/advancedcommerceapi/taxcode
    """
