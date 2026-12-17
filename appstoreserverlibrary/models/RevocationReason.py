# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

from enum import IntEnum

from .LibraryUtility import AppStoreServerLibraryEnumMeta

class RevocationReason(IntEnum, metaclass=AppStoreServerLibraryEnumMeta):
    """
    The reason for a revoked transaction.

    https://developer.apple.com/documentation/appstoreserverapi/revocationreason
    """
    REFUNDED_FOR_OTHER_REASON = 0
    """
    The App Store refunded the transaction for other reasons, for example, an accidental purchase.
    """

    REFUNDED_DUE_TO_ISSUE = 1
    """
    The App Store refunded the transaction due to an actual or perceived issue within your app.
    """

    REFUNDED_DUE_TO_BUNDLE_UPGRADE = 2
    """
    The App Store refunded the transaction because the customer upgraded to a subscription bundle that includes this product.
    """
