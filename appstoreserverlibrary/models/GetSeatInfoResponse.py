# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List
from uuid import UUID

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class GetSeatInfoResponse:
    """
    A response that contains the seat counts and the seat claims of a group subscription that uses developer-hosted invitations.

    https://developer.apple.com/documentation/appstoreserverapi/getseatinforesponse
    """

    availableSeatCount: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The number of seats that are available to claim.

    https://developer.apple.com/documentation/appstoreserverapi/availableseatcount
    """

    totalSeatCount: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The total number of seats in the subscription.

    https://developer.apple.com/documentation/appstoreserverapi/totalseatcount
    """

    assignedSeatClaimIds: Optional[List[UUID]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    An array of the identifiers of the active seat claims.

    https://developer.apple.com/documentation/appstoreserverapi/seatclaimid
    """
