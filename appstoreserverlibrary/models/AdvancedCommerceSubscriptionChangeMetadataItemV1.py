# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceEffective import AdvancedCommerceEffective
from .AdvancedCommercePartner import AdvancedCommercePartner
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import AttrsRawValueAware, validate_not_none

@define
class AdvancedCommerceSubscriptionChangeMetadataItemV1(AttrsRawValueAware):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionchangemetadataitemv1
    """

    currentSKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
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

    SKU: Optional[str] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.sku_validator))
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    description: Optional[str] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.description_validator))
    """
    A string you provide that describes a SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/description
    """

    displayName: Optional[str] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.display_name_validator))
    """
    A string with a product name that you can localize and is suitable for display to customers.

    https://developer.apple.com/documentation/advancedcommerceapi/displayname
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """
