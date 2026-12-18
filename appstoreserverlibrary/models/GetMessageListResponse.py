# Copyright (c) 2025 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .GetMessageListResponseItem import GetMessageListResponseItem
from .LibraryUtility import validate_not_none

@define
class GetMessageListResponse:
    """
    A response that contains status information for all messages.

    https://developer.apple.com/documentation/retentionmessaging/getmessagelistresponse
    """

    messageIdentifiers: Optional[List[GetMessageListResponseItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    An array of all message identifiers and their message states.

    https://developer.apple.com/documentation/retentionmessaging/getmessagelistresponseitem
    """
