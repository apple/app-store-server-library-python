# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .AdvancedCommerceRefundReason import AdvancedCommerceRefundReason
from .AdvancedCommerceRefundType import AdvancedCommerceRefundType
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import AttrsRawValueAware, validate_not_none

@define
class AdvancedCommerceRefundItem(AttrsRawValueAware):
    """
    Information about the item to refund, such as its SKU, the type of refund, and whether to revoke entitlement.

    https://developer.apple.com/documentation/advancedcommerceapi/refunditem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    refundReason: AdvancedCommerceRefundReason = AdvancedCommerceRefundReason.create_main_attr('rawRefundReason', raw_required=True, kw_only=True)
    """
    A reason to request a refund.

    https://developer.apple.com/documentation/advancedcommerceapi/refundreason
    """

    rawRefundReason: str = AdvancedCommerceRefundReason.create_raw_attr('refundReason', required=True)
    """
    See refundReason
    """

    refundType: AdvancedCommerceRefundType = AdvancedCommerceRefundType.create_main_attr('rawRefundType', raw_required=True, kw_only=True)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/refunditem
    """

    rawRefundType: str = AdvancedCommerceRefundType.create_raw_attr('refundType', required=True)
    """
    See refundType
    """

    revoke: bool = attr.ib(kw_only=True, validator=validate_not_none)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/refunditem
    """

    refundAmount: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    A refund amount, in milliunits of the currency.

    https://developer.apple.com/documentation/advancedcommerceapi/refundamount
    """
