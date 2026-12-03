# Copyright (c) 2026 Apple Inc. Licensed under MIT License.

from enum import Enum

from .LibraryUtility import AppStoreServerLibraryEnumMeta

class InvitationManagement(str, Enum, metaclass=AppStoreServerLibraryEnumMeta):
    """
    A value that indicates whether Apple or your app hosts the invitations to the seats of a multiseat purchase.

    https://developer.apple.com/documentation/appstoreserverapi/invitationmanagement
    """
    APPLE = "APPLE"
    """
    The subscription uses invitations that Apple hosts.
    """

    DEVELOPER = "DEVELOPER"
    """
    The subscription uses invitations that your app hosts.
    """
