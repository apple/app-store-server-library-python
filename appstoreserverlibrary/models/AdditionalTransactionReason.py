# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from enum import Enum

from .LibraryUtility import AppStoreServerLibraryEnumMeta

class AdditionalTransactionReason(str, Enum, metaclass=AppStoreServerLibraryEnumMeta):
    """
    The reason that more than one transaction represents a subscription period.

    https://developer.apple.com/documentation/appstoreserverapi/additionaltransactionreason
    """
    SEAT_ADDITION = "SEAT_ADDITION"
    """
    The group purchaser added seats to the subscription during the period.
    """
