# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import List

from attr import define
import attr

from .AdvancedCommerceBundleItemsDetailsItem import AdvancedCommerceBundleItemsDetailsItem
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceBundleItemsDetailsResponse:
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitemsdetailsresponse
    """

    items: List[AdvancedCommerceBundleItemsDetailsItem] = attr.ib(kw_only=True, validator=[validate_not_none, attr.validators.deep_iterable(validate_not_none)])
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitemsdetailsitem
    """
