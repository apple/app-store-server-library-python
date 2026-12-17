# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List
from uuid import UUID

from attr import define
import attr

from .Environment import Environment
from .LibraryUtility import AttrsRawValueAware, validate_not_none

@define
class UnclaimInfo(AttrsRawValueAware):
    """
    The payload data that identifies the seat claims the App Store unclaimed in a group subscription that uses developer-hosted invitations.

    https://developer.apple.com/documentation/appstoreservernotifications/unclaiminfo
    """

    appAppleId: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The unique identifier of the app that the notification applies to.

    https://developer.apple.com/documentation/appstoreservernotifications/appappleid
    """

    bundleId: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The bundle identifier of the app.

    https://developer.apple.com/documentation/appstoreservernotifications/bundleid
    """

    environment: Optional[Environment] = Environment.create_main_attr('rawEnvironment', kw_only=True)
    """
    The server environment that the notification applies to, either sandbox or production.

    https://developer.apple.com/documentation/appstoreservernotifications/environment
    """

    rawEnvironment: Optional[str] = Environment.create_raw_attr('environment')
    """
    See environment
    """

    originalTransactionId: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The original transaction identifier of the group purchaser’s subscription.

    https://developer.apple.com/documentation/appstoreservernotifications/originaltransactionid
    """

    unclaimSeatIds: Optional[List[UUID]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    An array of the identifiers of the seat claims that the App Store unclaimed.

    https://developer.apple.com/documentation/appstoreservernotifications/unclaimseatids
    """
