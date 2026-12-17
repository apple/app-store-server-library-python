# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .LastTransactionsItem import LastTransactionsItem
from .LibraryUtility import validate_not_none

@define
class SubscriptionGroupIdentifierItem:
    """
    Information for auto-renewable subscriptions, including signed transaction information and signed renewal information, for one subscription group.

    https://developer.apple.com/documentation/appstoreserverapi/subscriptiongroupidentifieritem
    """

    subscriptionGroupIdentifier: Optional[str] = attr.ib(default=None, kw_only=True)
    """
    The subscription group identifier of the auto-renewable subscriptions in the lastTransactions array.

    https://developer.apple.com/documentation/appstoreserverapi/subscriptiongroupidentifier
    """

    lastTransactions: Optional[List[LastTransactionsItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    An array of the most recent App Store-signed transaction information and App Store-signed renewal information for all auto-renewable subscriptions in the subscription group.

    https://developer.apple.com/documentation/appstoreserverapi/lasttransactionsitem
    """
