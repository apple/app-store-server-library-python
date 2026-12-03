# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional
from uuid import UUID

from attr import define
import attr

@define
class ClaimSeatResponse:
    """
    A response that contains the identifier of a seat claim.

    https://developer.apple.com/documentation/appstoreserverapi/claimseatresponse
    """

    seatClaimId: Optional[UUID] = attr.ib(default=None, kw_only=True)
    """
    The identifier of the seat claim that the request created.

    https://developer.apple.com/documentation/appstoreserverapi/seatclaimid
    """
