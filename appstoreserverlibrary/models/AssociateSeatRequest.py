# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from attr import define
import attr

from .LibraryUtility import validate_not_none

@define
class AssociateSeatRequest:
    """
    The request body that contains the app transaction identifier of the customer who occupies a claimed seat.

    https://developer.apple.com/documentation/appstoreserverapi/associateseatrequest
    """

    appTransactionId: str = attr.ib(kw_only=True, validator=validate_not_none)
    """
    The app transaction identifier of the customer who occupies the seat.

    https://developer.apple.com/documentation/appstoreserverapi/apptransactionid
    """
