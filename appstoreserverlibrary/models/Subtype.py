# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

from enum import Enum

from .LibraryUtility import AppStoreServerLibraryEnumMeta

class Subtype(str, Enum, metaclass=AppStoreServerLibraryEnumMeta):
    """
    A string that provides details about select notification types in version 2.

    https://developer.apple.com/documentation/appstoreservernotifications/subtype
    """
    ACCEPTED = "ACCEPTED"
    """
    Applies to the PRICE_INCREASE notificationType.
    """

    ACTIVE_TOKEN_REMINDER = "ACTIVE_TOKEN_REMINDER"
    """
    Applies to the EXTERNAL_PURCHASE_TOKEN notificationType.
    """

    AUTO_RENEW_DISABLED = "AUTO_RENEW_DISABLED"
    """
    Applies to the DID_CHANGE_RENEWAL_STATUS notificationType.
    """

    AUTO_RENEW_ENABLED = "AUTO_RENEW_ENABLED"
    """
    Applies to the DID_CHANGE_RENEWAL_STATUS notificationType.
    """

    BILLING_RECOVERY = "BILLING_RECOVERY"
    """
    Applies to the DID_RENEW notificationType.
    """

    BILLING_RETRY = "BILLING_RETRY"
    """
    Applies to the EXPIRED notificationType.
    """

    BUNDLE_PLAN_CHANGE = "BUNDLE_PLAN_CHANGE"
    """
    Applies to the SUBSCRIBED, REFUND, DID_CHANGE_RENEWAL_STATUS, and EXPIRED notificationType values.
    """

    CREATED = "CREATED"
    """
    Applies to the EXTERNAL_PURCHASE_TOKEN notificationType.
    """

    DECREASE_QUANTITY = "DECREASE_QUANTITY"
    """
    Applies to the DID_CHANGE_RENEWAL_PREF notificationType.
    """

    DOWNGRADE = "DOWNGRADE"
    """
    Applies to the DID_CHANGE_RENEWAL_PREF and OFFER_REDEEMED notificationType.
    """

    FAILURE = "FAILURE"
    """
    Applies to the RENEWAL_EXTENSION notificationType.
    """

    GRACE_PERIOD = "GRACE_PERIOD"
    """
    Applies to the DID_FAIL_TO_RENEW notificationType.
    """

    INCREASE_QUANTITY = "INCREASE_QUANTITY"
    """
    Applies to the DID_CHANGE_RENEWAL_PREF notificationType.
    """

    INITIAL_BUY = "INITIAL_BUY"
    """
    Applies to the SUBSCRIBED notificationType.
    """

    PENDING = "PENDING"
    """
    Applies to the PRICE_INCREASE notificationType.
    """

    PRICE_INCREASE = "PRICE_INCREASE"
    """
    Applies to the EXPIRED notificationType.
    """

    PRODUCT_NOT_FOR_SALE = "PRODUCT_NOT_FOR_SALE"
    """
    Applies to the EXPIRED notificationType.
    """

    RESUBSCRIBE = "RESUBSCRIBE"
    """
    Applies to the SUBSCRIBED notificationType.
    """

    SEATS = "SEATS"
    """
    Applies to the REFUND notificationType.
    """

    SUMMARY = "SUMMARY"
    """
    Applies to the RENEWAL_EXTENSION notificationType.
    """

    UPGRADE = "UPGRADE"
    """
    Applies to the DID_CHANGE_RENEWAL_PREF and OFFER_REDEEMED notificationType.
    """

    UNREPORTED = "UNREPORTED"
    """
    Applies to the EXTERNAL_PURCHASE_TOKEN notificationType.
    """

    VOLUNTARY = "VOLUNTARY"
    """
    Applies to the EXPIRED notificationType.
    """
