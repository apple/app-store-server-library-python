# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

from enum import Enum

from .LibraryUtility import AppStoreServerLibraryEnumMeta

class NotificationTypeV2(str, Enum, metaclass=AppStoreServerLibraryEnumMeta):
    """
    The type that describes the In-App Purchase or external purchase event for which the App Store sends the version 2 notification.

    https://developer.apple.com/documentation/appstoreservernotifications/notificationtype
    """
    CONSUMPTION_REQUEST = "CONSUMPTION_REQUEST"
    """
    A notification type that indicates that the customer initiated a refund request for any product type (consumable, non-consumable, non-renewing subscription, or auto-renewable subscription), and the App Store is requesting that you provide consumption data.
    """

    DID_CHANGE_RENEWAL_PREF = "DID_CHANGE_RENEWAL_PREF"
    """
    A notification type that, along with its subtype, indicates that the customer made a change to their subscription plan.
    """

    DID_CHANGE_RENEWAL_STATUS = "DID_CHANGE_RENEWAL_STATUS"
    """
    A notification type that, along with its subtype, indicates that the customer made a change to the subscription renewal status.
    """

    DID_FAIL_TO_RENEW = "DID_FAIL_TO_RENEW"
    """
    A notification type that, along with its subtype, indicates that the subscription failed to renew due to a billing issue.
    """

    DID_RENEW = "DID_RENEW"
    """
    A notification type that, along with its subtype, indicates that the subscription successfully renewed.
    """

    EXPIRED = "EXPIRED"
    """
    A notification type that, along with its subtype, indicates that a subscription expired.
    """

    EXTERNAL_PURCHASE_TOKEN = "EXTERNAL_PURCHASE_TOKEN"
    """
    A notification type that applies only to apps that get tokens from the External Purchase or TransactionReporting APIs.
    """

    GRACE_PERIOD_EXPIRED = "GRACE_PERIOD_EXPIRED"
    """
    A notification type that indicates that the billing grace period has ended without renewing the subscription, so you can turn off access to the service or content.
    """

    METADATA_UPDATE = "METADATA_UPDATE"
    """
    A notification type that indicates you used the Change Subscription Metadata endpoint to change the metadata for a subscription.
    """

    MIGRATION = "MIGRATION"
    """
    A notification type that indicates you used the Migrate a Subscription to Advanced Commerce API endpoint.
    """

    OFFER_REDEEMED = "OFFER_REDEEMED"
    """
    A notification type that, along with its subtype, indicates that a customer with an active subscription redeemed a subscription offer.
    """

    ONE_TIME_CHARGE = "ONE_TIME_CHARGE"
    """
    A notification type that indicates the customer purchased a consumable, non-consumable, or non-renewing subscription.
    """

    PRICE_CHANGE = "PRICE_CHANGE"
    """
    A notification type that indicates that you called the Change Subscription Price endpoint.
    """

    PRICE_INCREASE = "PRICE_INCREASE"
    """
    A notification type that, along with its subtype, indicates that the system has informed the customer of an auto-renewable subscription price increase.
    """

    REFUND = "REFUND"
    """
    A notification type that indicates that the App Store successfully refunded a transaction for a consumable In-App Purchase, a non-consumable In-App Purchase, an auto-renewable subscription, or a non-renewing subscription.
    """

    REFUND_DECLINED = "REFUND_DECLINED"
    """
    A notification type that indicates the App Store declined a refund request.
    """

    REFUND_REVERSED = "REFUND_REVERSED"
    """
    A notification type that indicates the App Store reversed a previously granted refund due to a dispute that the customer raised.
    """

    RENEWAL_EXTENDED = "RENEWAL_EXTENDED"
    """
    A notification type that indicates the App Store extended the subscription renewal date for a specific subscription.
    """

    RENEWAL_EXTENSION = "RENEWAL_EXTENSION"
    """
    A notification type that, along with its subtype, indicates that the App Store is attempting to extend the subscription renewal date that you request by calling Extend Subscription Renewal Dates for All Active Subscribers.
    """

    RESCIND_CONSENT = "RESCIND_CONSENT"
    """
    A notification type that indicates the parent or guardian has withdrawn consent for a child’s app usage.
    """

    REVOKE = "REVOKE"
    """
    A notification type that indicates that an In-App Purchase the customer was entitled to through Family Sharing, or through an organization or group, is no longer available.
    """

    SUBSCRIBED = "SUBSCRIBED"
    """
    A notification type that, along with its subtype, indicates that the customer subscribed to an auto-renewable subscription.
    """

    TEST = "TEST"
    """
    A notification type that the App Store server sends when you request it by calling the Request a Test Notification endpoint.
    """

    UNCLAIM_SEATS = "UNCLAIM_SEATS"
    """
    A notification type that indicates the App Store unclaimed one or more seats of a group subscription that uses developer-hosted invitations, where the invitationManagement value is DEVELOPER.
    """
