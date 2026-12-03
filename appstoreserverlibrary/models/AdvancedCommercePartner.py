# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class AdvancedCommercePartner:
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """

    id: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The unique identifier you set for the mini app partner.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """

    name: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The name of the mini app partner.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """
