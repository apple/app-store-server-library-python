# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceModifyBundleItem import AdvancedCommerceModifyBundleItem
from .AdvancedCommerceOffer import AdvancedCommerceOffer
from .AdvancedCommercePartner import AdvancedCommercePartner
from .AdvancedCommercePeriod import AdvancedCommercePeriod
from .AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import AttrsRawValueAware, validate_not_none

@define
class AdvancedCommerceSubscriptionModifyChangeItem(AttrsRawValueAware):
    """
    The data your app provides to change an item of an auto-renewable subscription.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmodifychangeitem
    """

    currentSKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The item’s current SKU.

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

    period: AdvancedCommercePeriod = AdvancedCommercePeriod.create_main_attr('rawPeriod', raw_required=True, kw_only=True)
    """
    The duration of a single cycle of an auto-renewable subscription.

    https://developer.apple.com/documentation/advancedcommerceapi/period
    """

    rawPeriod: str = AdvancedCommercePeriod.create_raw_attr('period', required=True)
    """
    See period
    """

    taxCode: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A tax code that applies to a SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/taxcode
    """

    SKU: Optional[str] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.sku_validator))
    """
    A new SKU for the item.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    bundleItems: Optional[List[AdvancedCommerceModifyBundleItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    https://developer.apple.com/documentation/advancedcommerceapi/modifybundleitem
    """

    finalQuantity: Optional[int] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.ge(1)))
    """
    The total number of seats for an item that a customer buys as a multiseat purchase, after the change.

    https://developer.apple.com/documentation/advancedcommerceapi/finalquantity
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

    transactionId: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The transaction identifier of the subscription to change.

    https://developer.apple.com/documentation/advancedcommerceapi/transactionid
    """
