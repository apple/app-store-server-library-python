# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceTransaction:
    """
    https://developer.apple.com/documentation/advancedcommerceapi/transaction
    """

    signedTransactionInfo: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    Transaction information signed by the App Store, in JSON Web Signature (JWS) Compact Serialization format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwstransaction
    """

    signedRenewalInfo: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    Subscription renewal information signed by the App Store, in JSON Web Signature (JWS) format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwsrenewalinfo
    """
