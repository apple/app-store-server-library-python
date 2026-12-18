# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AdvancedCommerceTransaction import AdvancedCommerceTransaction
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceTransactionsResponse:
    """
    https://developer.apple.com/documentation/advancedcommerceapi/transactionsresponse
    """

    transactions: List[AdvancedCommerceTransaction] = attr.ib(kw_only=True, validator=[validate_not_none, attr.validators.deep_iterable(validate_not_none)])
    """
    https://developer.apple.com/documentation/advancedcommerceapi/transaction
    """

    signedRenewalInfo: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    Subscription renewal information signed by the App Store, in JSON Web Signature (JWS) format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwsrenewalinfo
    """

    signedTransactionInfo: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    Transaction information signed by the App Store, in JSON Web Signature (JWS) Compact Serialization format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwstransaction
    """
