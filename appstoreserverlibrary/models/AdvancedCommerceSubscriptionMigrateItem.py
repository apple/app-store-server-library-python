# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from typing import Optional, List

from attr import define
import attr

from .AbstractAdvancedCommerceItem import AbstractAdvancedCommerceItem
from .AdvancedCommerceMigrateBundleItem import AdvancedCommerceMigrateBundleItem
from .AdvancedCommercePartner import AdvancedCommercePartner
from .HelperValidationUtils import HelperValidationUtils

@define
class AdvancedCommerceSubscriptionMigrateItem(AbstractAdvancedCommerceItem):
    """
    The SKU, description, and display name to use for a migrated subscription item.

    https://developer.apple.com/documentation/advancedcommerceapi/subscriptionmigrateitem
    """

    SKU: str = attr.ib(kw_only=True, validator=HelperValidationUtils.sku_validator)
    """
    The SKU to use for the migrated item.

    https://developer.apple.com/documentation/advancedcommerceapi/sku
    """

    description: str = attr.ib(kw_only=True, validator=HelperValidationUtils.description_validator)
    """
    The description of the SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/description
    """

    displayName: str = attr.ib(kw_only=True, validator=HelperValidationUtils.display_name_validator)
    """
    The display name of the SKU.

    https://developer.apple.com/documentation/advancedcommerceapi/displayname
    """

    bundleItems: Optional[List[AdvancedCommerceMigrateBundleItem]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(attr.validators.and_(HelperValidationUtils.items_validator, attr.validators.min_len(2), attr.validators.max_len(15))))
    """
    https://developer.apple.com/documentation/advancedcommerceapi/migratebundleitem
    """

    partners: Optional[List[AdvancedCommercePartner]] = attr.ib(default=None, kw_only=True, validator=attr.validators.optional(HelperValidationUtils.items_validator))
    """
    The identifier and name of a mini app partner associated with a purchase.

    https://developer.apple.com/documentation/advancedcommerceapi/partner
    """
