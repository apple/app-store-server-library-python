# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .InvitationManagement import InvitationManagement
from .LibraryUtility import AttrsRawValueAware, validate_not_none
from .MultiSeatPriceTier import MultiSeatPriceTier

@define
class TransactionMultiSeatInfo(AttrsRawValueAware):
    """
    Information about the seats in a transaction for a subscription that a customer buys as a multiseat purchase.

    https://developer.apple.com/documentation/appstoreserverapi/transactionmultiseatinfo
    """

    invitationManagement: Optional[InvitationManagement] = InvitationManagement.create_main_attr('rawInvitationManagement', kw_only=True)
    """
    A value that indicates whether Apple or your app hosts the invitations to the seats of the purchase.

    https://developer.apple.com/documentation/appstoreserverapi/invitationmanagement
    """

    rawInvitationManagement: Optional[str] = InvitationManagement.create_raw_attr('invitationManagement')
    """
    See invitationManagement
    """

    priceTiers: Optional[List[MultiSeatPriceTier]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.deep_iterable(validate_not_none)))
    """
    An array of price tiers, each containing a price per seat and the number of seats in this transaction at that price.

    https://developer.apple.com/documentation/appstoreserverapi/multiseatpricetier
    """

    revokedSeatQuantity: Optional[int] = attr.ib(default=None, kw_only=True)
    """
    The number of seats in this transaction that a seat-based refund revoked.

    https://developer.apple.com/documentation/appstoreserverapi/revokedseatquantity
    """
