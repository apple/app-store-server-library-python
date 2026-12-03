# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class ClaimSeatRequest:
    """
    The request body that contains the information to claim a seat in a group subscription that uses developer-hosted invitations.

    https://developer.apple.com/documentation/appstoreserverapi/claimseatrequest
    """

    requestIdentifier: str = attr.ib(kw_only=True, validator=[validate_not_none, attr.validators.max_len(128)])
    """
    A unique identifier you generate for the claim, which makes the request safe to repeat.

    https://developer.apple.com/documentation/appstoreserverapi/requestidentifier
    """

    appTransactionId: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The app transaction identifier of the customer who occupies the seat.

    https://developer.apple.com/documentation/appstoreserverapi/apptransactionid
    """
