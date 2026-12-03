# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .MultiSeatPriceTier import MultiSeatPriceTier

@define
class RenewalMultiSeatInfo:
    """
    Information about the seats in the next renewal of a subscription that renews as a multiseat purchase.

    https://developer.apple.com/documentation/appstoreserverapi/renewalmultiseatinfo
    """

    renewalPriceTiers: Optional[List[MultiSeatPriceTier]] = attr.ib(default=None, kw_only=True)
    """
    An array of price tiers, each containing a price per seat and the number of seats at that price for the next renewal.

    https://developer.apple.com/documentation/appstoreserverapi/multiseatpricetier
    """
