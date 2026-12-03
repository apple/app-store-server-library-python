# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from attr import define
import attr

from .AdvancedCommerceOfferPeriod import AdvancedCommerceOfferPeriod
from .AdvancedCommerceOfferReason import AdvancedCommerceOfferReason
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import AttrsRawValueAware, validate_not_none

@define
class AdvancedCommerceOfferV1(AttrsRawValueAware):
    """
    https://developer.apple.com/documentation/advancedcommerceapi/offerv1
    """

    period: AdvancedCommerceOfferPeriod = AdvancedCommerceOfferPeriod.create_main_attr('rawPeriod', raw_required=True, kw_only=True)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/offerv1
    """

    rawPeriod: str = AdvancedCommerceOfferPeriod.create_raw_attr('period', required=True)
    """
    See period
    """

    periodCount: int = attr.ib(kw_only=True, validator=HelperValidationUtils.period_count_validator)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/offerv1
    """

    price: int = attr.ib(kw_only=True, validator=validate_not_none)
    """
    A price, in milliunits of a currency, for an Advanced Commerce API SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/price
    """

    reason: AdvancedCommerceOfferReason = AdvancedCommerceOfferReason.create_main_attr('rawReason', raw_required=True, kw_only=True)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/offerv1
    """

    rawReason: str = AdvancedCommerceOfferReason.create_raw_attr('reason', required=True)
    """
    See reason
    """
