# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import List

from attr import define
import attr

from .AdvancedCommerceBundleItemsDetailsBundleItem import AdvancedCommerceBundleItemsDetailsBundleItem
from .HelperValidationUtils import HelperValidationUtils
from .LibraryUtility import validate_not_none

@define
class AdvancedCommerceBundleItemsDetailsItem:
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitemsdetailsitem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The product identifier of an Apple In-App Purchase product you manage in your own system.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    bundleItems: List[AdvancedCommerceBundleItemsDetailsBundleItem] = attr.ib(kw_only=True, validator=[validate_not_none, attr.validators.deep_iterable(validate_not_none)])
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitemsdetailsbundleitem
    """

    isUnbundleable: bool = attr.ib(kw_only=True, validator=validate_not_none)
    """
    https://developer.apple.com/documentation/advancedcommerceapi/bundleitemsdetailsitem
    """
