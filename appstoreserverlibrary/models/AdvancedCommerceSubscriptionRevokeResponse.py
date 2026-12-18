# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceResponse import AbstractAdvancedCommerceResponse
from .AdvancedCommerceBundleTransaction import AdvancedCommerceBundleTransaction
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceSubscriptionRevokeResponse(AbstractAdvancedCommerceResponse):
    """
    The response body for a successful revoke-subscription request.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionrevokeresponse
    """

    signedRenewalInfo: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    Subscription renewal information signed by the App Store, in JSON Web Signature (JWS) format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwsrenewalinfo
    """

    signedTransactionInfo: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    Transaction information signed by the App Store, in JWS Compact Serialization format.

    https://developer.apple.com/documentation/advancedcommerceapi/jwstransaction
    """

    transactions: Optional[List[AdvancedCommerceBundleTransaction]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundletransaction
    """

    def __init__(self, *, signedRenewalInfo: str, signedTransactionInfo: str, transactions: Optional[List[AdvancedCommerceBundleTransaction]] = None):
        super().__init__(signedRenewalInfo=signedRenewalInfo, signedTransactionInfo=signedTransactionInfo)
        self.transactions = transactions
