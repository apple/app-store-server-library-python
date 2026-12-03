# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

import json
from typing import Optional
import unittest
from uuid import UUID

from cattrs.errors import ClassValidationError
import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

from appstoreserverlibrary.models.AdditionalTransactionReason import AdditionalTransactionReason
from appstoreserverlibrary.models.AutoRenewStatus import AutoRenewStatus
from appstoreserverlibrary.models.BillingPlanType import BillingPlanType
from appstoreserverlibrary.models.ConsumptionRequestReason import ConsumptionRequestReason
from appstoreserverlibrary.models.Environment import Environment
from appstoreserverlibrary.models.ExpirationIntent import ExpirationIntent
from appstoreserverlibrary.models.InAppOwnershipType import InAppOwnershipType
from appstoreserverlibrary.models.InvitationManagement import InvitationManagement
from appstoreserverlibrary.models.JWSTransactionDecodedPayload import JWSTransactionDecodedPayload
from appstoreserverlibrary.models.LibraryUtility import _get_cattrs_converter
from appstoreserverlibrary.models.NotificationTypeV2 import NotificationTypeV2
from appstoreserverlibrary.models.OfferDiscountType import OfferDiscountType
from appstoreserverlibrary.models.OfferType import OfferType
from appstoreserverlibrary.models.PriceIncreaseStatus import PriceIncreaseStatus
from appstoreserverlibrary.models.PurchasePlatform import PurchasePlatform
from appstoreserverlibrary.models.RenewalBillingPlanType import RenewalBillingPlanType
from appstoreserverlibrary.models.ResponseBodyV2DecodedPayload import ResponseBodyV2DecodedPayload
from appstoreserverlibrary.models.RevocationReason import RevocationReason
from appstoreserverlibrary.models.RevocationType import RevocationType
from appstoreserverlibrary.models.Status import Status
from appstoreserverlibrary.models.StoreType import StoreType
from appstoreserverlibrary.models.Subtype import Subtype
from appstoreserverlibrary.models.TokenType import TokenType
from appstoreserverlibrary.models.TransactionReason import TransactionReason
from appstoreserverlibrary.models.Type import Type
from appstoreserverlibrary.models.AdvancedCommerceBundleItem import AdvancedCommerceBundleItem
from appstoreserverlibrary.models.AdvancedCommercePartner import AdvancedCommercePartner
from appstoreserverlibrary.models.AdvancedCommercePeriod import AdvancedCommercePeriod
from appstoreserverlibrary.models.AdvancedCommercePriceIncreaseInfoStatus import AdvancedCommercePriceIncreaseInfoStatus
from appstoreserverlibrary.models.AdvancedCommerceRefundReason import AdvancedCommerceRefundReason
from appstoreserverlibrary.models.AdvancedCommerceRefundType import AdvancedCommerceRefundType
from appstoreserverlibrary.models.AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from appstoreserverlibrary.signed_data_verifier import VerificationException, VerificationStatus

from tests.util import create_signed_data_from_json, get_default_signed_data_verifier, get_signed_data_verifier, read_data_from_file

class DecodedPayloads(unittest.TestCase):
    def test_app_transaction_decoding(self):
        signed_app_transaction = create_signed_data_from_json('tests/resources/models/appTransaction.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        app_transaction = signed_data_verifier.verify_and_decode_app_transaction(signed_app_transaction)
        self.assertEqual(Environment.LOCAL_TESTING, app_transaction.receiptType)
        self.assertEqual("LocalTesting", app_transaction.rawReceiptType)
        self.assertEqual(531412, app_transaction.appAppleId)
        self.assertEqual("com.example", app_transaction.bundleId)
        self.assertEqual("1.2.3", app_transaction.applicationVersion)
        self.assertEqual(512, app_transaction.versionExternalIdentifier)
        self.assertEqual(1698148900000, app_transaction.receiptCreationDate)
        self.assertEqual(1698148800000, app_transaction.originalPurchaseDate)
        self.assertEqual("1.1.2", app_transaction.originalApplicationVersion)
        self.assertEqual("device_verification_value", app_transaction.deviceVerification)
        self.assertEqual(UUID("48ccfa42-7431-4f22-9908-7e88983e105a"), app_transaction.deviceVerificationNonce)
        self.assertEqual(1698148700000, app_transaction.preorderDate)
        self.assertEqual("71134", app_transaction.appTransactionId)
        self.assertEqual(PurchasePlatform.IOS, app_transaction.originalPlatform)
        self.assertEqual("iOS", app_transaction.rawOriginalPlatform)
        self.assertEqual(StoreType.CONSUMER, app_transaction.storeType)
        self.assertEqual("CONSUMER", app_transaction.rawStoreType)

    def test_transaction_decoding(self):
        signed_transaction = create_signed_data_from_json('tests/resources/models/signedTransaction.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        transaction = signed_data_verifier.verify_and_decode_transaction(signed_transaction)
        
        self.assertEqual("12345", transaction.originalTransactionId)
        self.assertEqual("23456", transaction.transactionId)
        self.assertEqual("34343", transaction.webOrderLineItemId)
        self.assertEqual("com.example", transaction.bundleId)
        self.assertEqual("com.example.product", transaction.productId)
        self.assertEqual("55555", transaction.subscriptionGroupIdentifier)
        self.assertEqual(1698148800000, transaction.originalPurchaseDate)
        self.assertEqual(1698148900000, transaction.purchaseDate)
        self.assertEqual(1698148950000, transaction.revocationDate)
        self.assertEqual(1698149000000, transaction.expiresDate)
        self.assertEqual(1, transaction.quantity)
        self.assertEqual(Type.AUTO_RENEWABLE_SUBSCRIPTION, transaction.type)
        self.assertEqual("Auto-Renewable Subscription", transaction.rawType)
        self.assertEqual(UUID("7e3fb20b-4cdb-47cc-936d-99d65f608138"), transaction.appAccountToken)
        self.assertEqual(InAppOwnershipType.PURCHASED, transaction.inAppOwnershipType)
        self.assertEqual("PURCHASED", transaction.rawInAppOwnershipType)
        self.assertEqual(1698148900000, transaction.signedDate)
        self.assertEqual(RevocationReason.REFUNDED_DUE_TO_ISSUE, transaction.revocationReason)
        self.assertEqual(1, transaction.rawRevocationReason)
        self.assertEqual("abc.123", transaction.offerIdentifier)
        self.assertTrue(transaction.isUpgraded)
        self.assertEqual(OfferType.INTRODUCTORY_OFFER, transaction.offerType)
        self.assertEqual(1, transaction.rawOfferType)
        self.assertEqual("USA", transaction.storefront)
        self.assertEqual("143441", transaction.storefrontId)
        self.assertEqual(TransactionReason.PURCHASE, transaction.transactionReason)
        self.assertEqual("PURCHASE", transaction.rawTransactionReason)
        self.assertEqual(Environment.LOCAL_TESTING, transaction.environment)
        self.assertEqual("LocalTesting", transaction.rawEnvironment)
        self.assertEqual(10990, transaction.price)
        self.assertEqual("USD", transaction.currency)
        self.assertEqual(OfferDiscountType.PAY_AS_YOU_GO, transaction.offerDiscountType)
        self.assertEqual("PAY_AS_YOU_GO", transaction.rawOfferDiscountType)
        self.assertEqual("71134", transaction.appTransactionId)
        self.assertEqual("P1Y", transaction.offerPeriod)
        self.assertIsNotNone(transaction.advancedCommerceInfo)
        info = transaction.advancedCommerceInfo
        self.assertIsNotNone(info.descriptors)
        self.assertEqual("Premium Plan", info.descriptors.description)
        self.assertEqual("Premium", info.descriptors.displayName)
        self.assertEqual(1500, info.estimatedTax)
        self.assertEqual(AdvancedCommercePeriod.P1M, info.period)
        self.assertEqual("P1M", info.rawPeriod)
        self.assertEqual("ref-12345", info.requestReferenceId)
        self.assertEqual("TAX_CODE_1", info.taxCode)
        self.assertEqual(8490, info.taxExclusivePrice)
        self.assertEqual("0.15", info.taxRate)
        self.assertIsNotNone(info.items)
        self.assertEqual(1, len(info.items))
        acItem = info.items[0]
        self.assertEqual("com.example.sku.premium", acItem.SKU)
        self.assertEqual("Premium feature", acItem.description)
        self.assertEqual("Premium Feature", acItem.displayName)
        self.assertEqual(9990, acItem.price)
        self.assertEqual(1698149200000, acItem.revocationDate)
        self.assertIsNotNone(acItem.refunds)
        self.assertEqual(1, len(acItem.refunds))
        refund = acItem.refunds[0]
        self.assertEqual(5000, refund.refundAmount)
        self.assertEqual(1698149100000, refund.refundDate)
        self.assertEqual(AdvancedCommerceRefundReason.FULFILLMENT_ISSUE, refund.refundReason)
        self.assertEqual("FULFILLMENT_ISSUE", refund.rawRefundReason)
        self.assertEqual(AdvancedCommerceRefundType.PRORATED, refund.refundType)
        self.assertEqual("PRORATED", refund.rawRefundType)
        self.assertEqual(2, refund.revokedSeatQuantity)
        self.assertEqual(AdvancedCommerceBundleItem(SKU="com.example.sku.bundle.item", description="Bundle item", displayName="Bundle Item", price=4990, taxCode="TAX_CODE_2", appAppleId=1234567890, appleProductId="com.example.bundle.item", previousTransactionId="11112"), acItem.bundleItem)
        self.assertEqual([AdvancedCommercePartner(id="partner-1", name="Partner One")], acItem.partners)
        self.assertEqual([AdvancedCommerceSeatPriceTier(maximumSeatQuantity=5, price=9990), AdvancedCommerceSeatPriceTier(price=7990)], acItem.seatPriceTiers)
        self.assertEqual(BillingPlanType.MONTHLY, transaction.billingPlanType)
        self.assertEqual("MONTHLY", transaction.rawBillingPlanType)
        self.assertIsNotNone(transaction.commitmentInfo)
        commitment = transaction.commitmentInfo
        self.assertEqual(3, commitment.billingPeriodNumber)
        self.assertEqual(1698150000000, commitment.commitmentExpiresDate)
        self.assertEqual(119880, commitment.commitmentPrice)
        self.assertEqual(12, commitment.totalBillingPeriods)
        self.assertEqual("11111", transaction.previousOriginalTransactionId)
        self.assertEqual(AdditionalTransactionReason.SEAT_ADDITION, transaction.additionalTransactionReason)
        self.assertEqual("SEAT_ADDITION", transaction.rawAdditionalTransactionReason)
        self.assertIsNotNone(transaction.multiSeatInfo)
        self.assertEqual(InvitationManagement.DEVELOPER, transaction.multiSeatInfo.invitationManagement)
        self.assertEqual("DEVELOPER", transaction.multiSeatInfo.rawInvitationManagement)
        self.assertEqual(1, len(transaction.multiSeatInfo.priceTiers))
        self.assertEqual(4990, transaction.multiSeatInfo.priceTiers[0].price)
        self.assertEqual(5, transaction.multiSeatInfo.priceTiers[0].quantity)
        self.assertEqual(1, transaction.multiSeatInfo.revokedSeatQuantity)

    def test_non_ascii_data_decoding_is_independent_of_the_default_charset(self):
        """
        The payload of a JWS is always UTF-8 encoded, so decoding it must not depend on the default charset of the interpreter.
        The expected values below are written as escape sequences so that this test does not depend on the encoding
        used to compile it either.
        """
        signed_transaction = create_signed_data_from_json('tests/resources/models/signedTransactionWithNonAsciiData.json')

        signed_data_verifier = get_default_signed_data_verifier()

        transaction = signed_data_verifier.verify_and_decode_transaction(signed_transaction)

        advanced_commerce_info = transaction.advancedCommerceInfo
        self.assertEqual("Abonnement Caf\u00e9 \u2014 5,99 \u20ac par mois", advanced_commerce_info.descriptors.description)
        self.assertEqual("Caf\u00e9 Premium", advanced_commerce_info.descriptors.displayName)
        self.assertEqual("\u30d7\u30ec\u30df\u30a2\u30e0\u6a5f\u80fd", advanced_commerce_info.items[0].description)
        self.assertEqual("\u30d7\u30ec\u30df\u30a2\u30e0", advanced_commerce_info.items[0].displayName)

    def test_transaction_with_revocation_decoding(self):
        signed_transaction = create_signed_data_from_json('tests/resources/models/signedTransactionWithRevocation.json')

        signed_data_verifier = get_default_signed_data_verifier()

        transaction = signed_data_verifier.verify_and_decode_transaction(signed_transaction)

        self.assertEqual("12345", transaction.originalTransactionId)
        self.assertEqual("23456", transaction.transactionId)
        self.assertEqual("34343", transaction.webOrderLineItemId)
        self.assertEqual("com.example", transaction.bundleId)
        self.assertEqual("com.example.product", transaction.productId)
        self.assertEqual("55555", transaction.subscriptionGroupIdentifier)
        self.assertEqual(1698148800000, transaction.originalPurchaseDate)
        self.assertEqual(1698148900000, transaction.purchaseDate)
        self.assertEqual(1698148950000, transaction.revocationDate)
        self.assertEqual(1698149000000, transaction.expiresDate)
        self.assertEqual(1, transaction.quantity)
        self.assertEqual(Type.AUTO_RENEWABLE_SUBSCRIPTION, transaction.type)
        self.assertEqual("Auto-Renewable Subscription", transaction.rawType)
        self.assertEqual(UUID("7e3fb20b-4cdb-47cc-936d-99d65f608138"), transaction.appAccountToken)
        self.assertEqual(InAppOwnershipType.PURCHASED, transaction.inAppOwnershipType)
        self.assertEqual("PURCHASED", transaction.rawInAppOwnershipType)
        self.assertEqual(1698148900000, transaction.signedDate)
        self.assertEqual(RevocationReason.REFUNDED_DUE_TO_ISSUE, transaction.revocationReason)
        self.assertEqual(1, transaction.rawRevocationReason)
        self.assertEqual("abc.123", transaction.offerIdentifier)
        self.assertTrue(transaction.isUpgraded)
        self.assertEqual(OfferType.INTRODUCTORY_OFFER, transaction.offerType)
        self.assertEqual(1, transaction.rawOfferType)
        self.assertEqual("USA", transaction.storefront)
        self.assertEqual("143441", transaction.storefrontId)
        self.assertEqual(TransactionReason.PURCHASE, transaction.transactionReason)
        self.assertEqual("PURCHASE", transaction.rawTransactionReason)
        self.assertEqual(Environment.LOCAL_TESTING, transaction.environment)
        self.assertEqual("LocalTesting", transaction.rawEnvironment)
        self.assertEqual(10990, transaction.price)
        self.assertEqual("USD", transaction.currency)
        self.assertEqual(OfferDiscountType.PAY_AS_YOU_GO, transaction.offerDiscountType)
        self.assertEqual("PAY_AS_YOU_GO", transaction.rawOfferDiscountType)
        self.assertEqual("71134", transaction.appTransactionId)
        self.assertEqual("P1Y", transaction.offerPeriod)
        self.assertEqual(RevocationType.REFUND_PRORATED, transaction.revocationType)
        self.assertEqual("REFUND_PRORATED", transaction.rawRevocationType)
        self.assertEqual(50000, transaction.revocationPercentage)

    def test_transaction_with_assigned_ownership_and_assignment_revoke_decoding(self):
        transaction_dict = json.loads(read_data_from_file('tests/resources/models/signedTransactionWithRevocation.json'))
        transaction_dict['inAppOwnershipType'] = 'ASSIGNED'
        transaction_dict['revocationType'] = 'ASSIGNMENT_REVOKE'

        transaction = _get_cattrs_converter(JWSTransactionDecodedPayload).structure(transaction_dict, JWSTransactionDecodedPayload)

        self.assertEqual(InAppOwnershipType.ASSIGNED, transaction.inAppOwnershipType)
        self.assertEqual("ASSIGNED", transaction.rawInAppOwnershipType)
        self.assertEqual(RevocationType.ASSIGNMENT_REVOKE, transaction.revocationType)
        self.assertEqual("ASSIGNMENT_REVOKE", transaction.rawRevocationType)


    
    def test_renewal_info_decoding(self):
        signed_renewal_info = create_signed_data_from_json('tests/resources/models/signedRenewalInfo.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        renewal_info = signed_data_verifier.verify_and_decode_renewal_info(signed_renewal_info)

        self.assertEqual(ExpirationIntent.CUSTOMER_CANCELLED, renewal_info.expirationIntent)
        self.assertEqual(1, renewal_info.rawExpirationIntent)
        self.assertEqual("12345", renewal_info.originalTransactionId)
        self.assertEqual("com.example.product.2", renewal_info.autoRenewProductId)
        self.assertEqual("com.example.product", renewal_info.productId)
        self.assertEqual(AutoRenewStatus.ON, renewal_info.autoRenewStatus)
        self.assertEqual(1, renewal_info.rawAutoRenewStatus)
        self.assertTrue(renewal_info.isInBillingRetryPeriod)
        self.assertEqual(PriceIncreaseStatus.CUSTOMER_HAS_NOT_RESPONDED, renewal_info.priceIncreaseStatus)
        self.assertEqual(0, renewal_info.rawPriceIncreaseStatus)
        self.assertEqual(1698148900000, renewal_info.gracePeriodExpiresDate)
        self.assertEqual(OfferType.PROMOTIONAL_OFFER, renewal_info.offerType)
        self.assertEqual(2, renewal_info.rawOfferType)
        self.assertEqual("abc.123", renewal_info.offerIdentifier)
        self.assertEqual(1698148800000, renewal_info.signedDate)
        self.assertEqual(Environment.LOCAL_TESTING, renewal_info.environment)
        self.assertEqual("LocalTesting", renewal_info.rawEnvironment)
        self.assertEqual(1698148800000, renewal_info.recentSubscriptionStartDate)
        self.assertEqual(1698148850000, renewal_info.renewalDate)
        self.assertEqual(9990, renewal_info.renewalPrice)
        self.assertEqual("USD", renewal_info.currency)
        self.assertEqual(OfferDiscountType.PAY_AS_YOU_GO, renewal_info.offerDiscountType)
        self.assertEqual("PAY_AS_YOU_GO", renewal_info.rawOfferDiscountType)
        self.assertEqual(['eligible1', 'eligible2'], renewal_info.eligibleWinBackOfferIds)
        self.assertEqual("71134", renewal_info.appTransactionId)
        self.assertEqual("P1Y", renewal_info.offerPeriod)
        self.assertEqual(UUID("7e3fb20b-4cdb-47cc-936d-99d65f608138"), renewal_info.appAccountToken)
        self.assertIsNotNone(renewal_info.advancedCommerceInfo)
        acInfo = renewal_info.advancedCommerceInfo
        self.assertEqual("token-abc-123", acInfo.consistencyToken)
        self.assertIsNotNone(acInfo.descriptors)
        self.assertEqual("Premium Plan", acInfo.descriptors.description)
        self.assertEqual("Premium", acInfo.descriptors.displayName)
        self.assertEqual(AdvancedCommercePeriod.P1M, acInfo.period)
        self.assertEqual("P1M", acInfo.rawPeriod)
        self.assertEqual("ref-12345", acInfo.requestReferenceId)
        self.assertEqual("TAX_CODE_1", acInfo.taxCode)
        self.assertIsNotNone(acInfo.items)
        self.assertEqual(1, len(acInfo.items))
        item = acInfo.items[0]
        self.assertEqual("com.example.sku.premium", item.SKU)
        self.assertEqual("Premium feature", item.description)
        self.assertEqual("Premium Feature", item.displayName)
        self.assertEqual(9990, item.price)
        self.assertIsNotNone(item.priceIncreaseInfo)
        self.assertEqual(["com.example.sku.1", "com.example.sku.2"], item.priceIncreaseInfo.dependentSKUs)
        self.assertEqual(12990, item.priceIncreaseInfo.price)
        self.assertEqual(AdvancedCommercePriceIncreaseInfoStatus.PENDING, item.priceIncreaseInfo.status)
        self.assertEqual("PENDING", item.priceIncreaseInfo.rawStatus)
        self.assertEqual(AdvancedCommerceBundleItem(SKU="com.example.sku.bundle.item", description="Bundle item", displayName="Bundle Item", price=4990), item.bundleItem)
        self.assertEqual([AdvancedCommercePartner(id="partner-1", name="Partner One")], item.partners)
        self.assertEqual([AdvancedCommerceSeatPriceTier(maximumSeatQuantity=10, price=8990)], item.seatRenewalPriceTiers)
        self.assertIsNotNone(renewal_info.commitmentInfo)
        commitment = renewal_info.commitmentInfo
        self.assertEqual("com.example.product.commitment", commitment.commitmentAutoRenewProductId)
        self.assertEqual(AutoRenewStatus.ON, commitment.commitmentAutoRenewStatus)
        self.assertEqual(1, commitment.rawCommitmentAutoRenewStatus)
        self.assertEqual(RenewalBillingPlanType.MONTHLY, commitment.commitmentRenewalBillingPlanType)
        self.assertEqual("MONTHLY", commitment.rawCommitmentRenewalBillingPlanType)
        self.assertEqual(1698149500000, commitment.commitmentRenewalDate)
        self.assertEqual(9990, commitment.commitmentRenewalPrice)
        self.assertEqual(RenewalBillingPlanType.MONTHLY, renewal_info.renewalBillingPlanType)
        self.assertEqual(6, renewal_info.renewalQuantity)
        self.assertIsNotNone(renewal_info.multiSeatInfo)
        self.assertEqual(1, len(renewal_info.multiSeatInfo.renewalPriceTiers))
        self.assertEqual(4490, renewal_info.multiSeatInfo.renewalPriceTiers[0].price)
        self.assertEqual(6, renewal_info.multiSeatInfo.renewalPriceTiers[0].quantity)
        self.assertEqual("MONTHLY", renewal_info.rawRenewalBillingPlanType)

    def test_notification_decoding(self):
        signed_notification = create_signed_data_from_json('tests/resources/models/signedNotification.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        notification = signed_data_verifier.verify_and_decode_notification(signed_notification)

        self.assertEqual(NotificationTypeV2.SUBSCRIBED, notification.notificationType)
        self.assertEqual("SUBSCRIBED", notification.rawNotificationType)
        self.assertEqual(Subtype.INITIAL_BUY, notification.subtype)
        self.assertEqual("INITIAL_BUY", notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNotNone(notification.data)
        self.assertIsNone(notification.summary)
        self.assertIsNone(notification.externalPurchaseToken)
        self.assertEqual(Environment.LOCAL_TESTING, notification.data.environment)
        self.assertEqual("LocalTesting", notification.data.rawEnvironment)
        self.assertEqual(41234, notification.data.appAppleId)
        self.assertEqual("com.example", notification.data.bundleId)
        self.assertEqual("1.2.3", notification.data.bundleVersion)
        self.assertEqual("signed_transaction_info_value", notification.data.signedTransactionInfo)
        self.assertEqual("signed_renewal_info_value", notification.data.signedRenewalInfo);
        self.assertEqual(Status.ACTIVE, notification.data.status)
        self.assertEqual(1, notification.data.rawStatus)
        self.assertIsNone(notification.data.consumptionRequestReason)
        self.assertIsNone(notification.data.rawConsumptionRequestReason)

    def test_consumption_request_notification_decoding(self):
        signed_notification = create_signed_data_from_json('tests/resources/models/signedConsumptionRequestNotification.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        notification = signed_data_verifier.verify_and_decode_notification(signed_notification)

        self.assertEqual(NotificationTypeV2.CONSUMPTION_REQUEST, notification.notificationType)
        self.assertEqual("CONSUMPTION_REQUEST", notification.rawNotificationType)
        self.assertIsNone(notification.subtype)
        self.assertIsNone(notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNotNone(notification.data)
        self.assertIsNone(notification.summary)
        self.assertIsNone(notification.externalPurchaseToken)
        self.assertEqual(Environment.LOCAL_TESTING, notification.data.environment)
        self.assertEqual("LocalTesting", notification.data.rawEnvironment)
        self.assertEqual(41234, notification.data.appAppleId)
        self.assertEqual("com.example", notification.data.bundleId)
        self.assertEqual("1.2.3", notification.data.bundleVersion)
        self.assertEqual("signed_transaction_info_value", notification.data.signedTransactionInfo)
        self.assertEqual("signed_renewal_info_value", notification.data.signedRenewalInfo);
        self.assertEqual(Status.ACTIVE, notification.data.status)
        self.assertEqual(1, notification.data.rawStatus)
        self.assertEqual(ConsumptionRequestReason.UNINTENDED_PURCHASE, notification.data.consumptionRequestReason)
        self.assertEqual("UNINTENDED_PURCHASE", notification.data.rawConsumptionRequestReason)
        
    def test_summary_notification_decoding(self):
        signed_summary_notification = create_signed_data_from_json('tests/resources/models/signedSummaryNotification.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        notification = signed_data_verifier.verify_and_decode_notification(signed_summary_notification)
        
        self.assertEqual(NotificationTypeV2.RENEWAL_EXTENSION, notification.notificationType)
        self.assertEqual("RENEWAL_EXTENSION", notification.rawNotificationType)
        self.assertEqual(Subtype.SUMMARY, notification.subtype)
        self.assertEqual("SUMMARY", notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNone(notification.data)
        self.assertIsNotNone(notification.summary)
        self.assertIsNone(notification.externalPurchaseToken)
        self.assertEqual(Environment.LOCAL_TESTING, notification.summary.environment)
        self.assertEqual("LocalTesting", notification.summary.rawEnvironment)
        self.assertEqual(41234, notification.summary.appAppleId)
        self.assertEqual("com.example", notification.summary.bundleId)
        self.assertEqual("com.example.product", notification.summary.productId)
        self.assertEqual(UUID("efb27071-45a4-4aca-9854-2a1e9146f265"), notification.summary.requestIdentifier)
        self.assertEqual(["CAN", "USA", "MEX"], notification.summary.storefrontCountryCodes)
        self.assertEqual(5, notification.summary.succeededCount)
        self.assertEqual(2, notification.summary.failedCount)
    
    def test_external_purchase_token_notification_decoding(self):
        signed_external_purchase_token_notification = create_signed_data_from_json('tests/resources/models/signedExternalPurchaseTokenNotification.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        def check_environment_and_bundle_id(bundle_id: Optional[str], app_apple_id: Optional[int], environment: Optional[Environment]):
            self.assertEqual("com.example", bundle_id)
            self.assertEqual(55555, app_apple_id)
            self.assertEqual(Environment.PRODUCTION, environment)

        signed_data_verifier._verify_notification = check_environment_and_bundle_id

        notification = signed_data_verifier.verify_and_decode_notification(signed_external_purchase_token_notification)
        
        self.assertEqual(NotificationTypeV2.EXTERNAL_PURCHASE_TOKEN, notification.notificationType)
        self.assertEqual("EXTERNAL_PURCHASE_TOKEN", notification.rawNotificationType)
        self.assertEqual(Subtype.UNREPORTED, notification.subtype)
        self.assertEqual("UNREPORTED", notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNone(notification.data)
        self.assertIsNone(notification.summary)
        self.assertIsNotNone(notification.externalPurchaseToken)
        self.assertEqual("b2158121-7af9-49d4-9561-1f588205523e", notification.externalPurchaseToken.externalPurchaseId)
        self.assertEqual(1698148950000, notification.externalPurchaseToken.tokenCreationDate)
        self.assertEqual(55555, notification.externalPurchaseToken.appAppleId)
        self.assertEqual("com.example", notification.externalPurchaseToken.bundleId)
        self.assertEqual(TokenType.ACQUISITION, notification.externalPurchaseToken.tokenType)
        self.assertEqual("ACQUISITION", notification.externalPurchaseToken.rawTokenType)
        self.assertEqual(1698149000000, notification.externalPurchaseToken.tokenExpirationDate)
    
    def test_external_purchase_token_sandbox_notification_decoding(self):
        signed_external_purchase_token_notification = create_signed_data_from_json('tests/resources/models/signedExternalPurchaseTokenSandboxNotification.json')
        
        signed_data_verifier = get_default_signed_data_verifier()

        def check_environment_and_bundle_id(bundle_id: Optional[str], app_apple_id: Optional[int], environment: Optional[Environment]):
            self.assertEqual("com.example", bundle_id)
            self.assertEqual(55555, app_apple_id)
            self.assertEqual(Environment.SANDBOX, environment)

        signed_data_verifier._verify_notification = check_environment_and_bundle_id

        notification = signed_data_verifier.verify_and_decode_notification(signed_external_purchase_token_notification)
        
        self.assertEqual(NotificationTypeV2.EXTERNAL_PURCHASE_TOKEN, notification.notificationType)
        self.assertEqual("EXTERNAL_PURCHASE_TOKEN", notification.rawNotificationType)
        self.assertEqual(Subtype.UNREPORTED, notification.subtype)
        self.assertEqual("UNREPORTED", notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNone(notification.data)
        self.assertIsNone(notification.summary)
        self.assertIsNotNone(notification.externalPurchaseToken)
        self.assertEqual("SANDBOX_b2158121-7af9-49d4-9561-1f588205523e", notification.externalPurchaseToken.externalPurchaseId)
        self.assertEqual(1698148950000, notification.externalPurchaseToken.tokenCreationDate)
        self.assertEqual(55555, notification.externalPurchaseToken.appAppleId)
        self.assertEqual("com.example", notification.externalPurchaseToken.bundleId)
        self.assertEqual(TokenType.ACQUISITION, notification.externalPurchaseToken.tokenType)
        self.assertEqual("ACQUISITION", notification.externalPurchaseToken.rawTokenType)
        self.assertEqual(1698149000000, notification.externalPurchaseToken.tokenExpirationDate)

    def test_external_purchase_token_core_technology_decoding(self):
        notification_dict = json.loads(read_data_from_file('tests/resources/models/signedExternalPurchaseTokenNotification.json'))
        notification_dict['externalPurchaseToken']['tokenType'] = 'CORE_TECHNOLOGY'

        notification = _get_cattrs_converter(ResponseBodyV2DecodedPayload).structure(notification_dict, ResponseBodyV2DecodedPayload)

        self.assertEqual(TokenType.CORE_TECHNOLOGY, notification.externalPurchaseToken.tokenType)
        self.assertEqual("CORE_TECHNOLOGY", notification.externalPurchaseToken.rawTokenType)
    
    def test_uuid_fields_decode_uppercase_values(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        verifier = get_default_signed_data_verifier()

        transaction_dict = json.loads(read_data_from_file('tests/resources/models/signedTransaction.json'))
        transaction_dict['appAccountToken'] = '7E3FB20B-4CDB-47CC-936D-99D65F608138'
        transaction = verifier.verify_and_decode_transaction(jwt.encode(payload=transaction_dict, key=private_key, algorithm='ES256'))
        self.assertEqual(UUID('7e3fb20b-4cdb-47cc-936d-99d65f608138'), transaction.appAccountToken)

        renewal_info_dict = json.loads(read_data_from_file('tests/resources/models/signedRenewalInfo.json'))
        renewal_info_dict['appAccountToken'] = '7E3FB20B-4CDB-47CC-936D-99D65F608138'
        renewal_info = verifier.verify_and_decode_renewal_info(jwt.encode(payload=renewal_info_dict, key=private_key, algorithm='ES256'))
        self.assertEqual(UUID('7e3fb20b-4cdb-47cc-936d-99d65f608138'), renewal_info.appAccountToken)

        app_transaction_dict = json.loads(read_data_from_file('tests/resources/models/appTransaction.json'))
        app_transaction_dict['deviceVerificationNonce'] = '48CCFA42-7431-4F22-9908-7E88983E105A'
        app_transaction = verifier.verify_and_decode_app_transaction(jwt.encode(payload=app_transaction_dict, key=private_key, algorithm='ES256'))
        self.assertEqual(UUID('48ccfa42-7431-4f22-9908-7e88983e105a'), app_transaction.deviceVerificationNonce)

    def test_uuid_fields_are_optional_when_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        verifier = get_default_signed_data_verifier()

        transaction_dict = json.loads(read_data_from_file('tests/resources/models/signedTransaction.json'))
        del transaction_dict['appAccountToken']
        transaction = verifier.verify_and_decode_transaction(jwt.encode(payload=transaction_dict, key=private_key, algorithm='ES256'))
        self.assertIsNone(transaction.appAccountToken)

        renewal_info_dict = json.loads(read_data_from_file('tests/resources/models/signedRenewalInfo.json'))
        del renewal_info_dict['appAccountToken']
        renewal_info = verifier.verify_and_decode_renewal_info(jwt.encode(payload=renewal_info_dict, key=private_key, algorithm='ES256'))
        self.assertIsNone(renewal_info.appAccountToken)

    def test_summary_request_identifier_decodes_into_uuid(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        verifier = get_default_signed_data_verifier()

        notification_dict = json.loads(read_data_from_file('tests/resources/models/signedSummaryNotification.json'))
        notification_dict['summary']['requestIdentifier'] = 'EFB27071-45A4-4ACA-9854-2A1E9146F265'
        notification = verifier.verify_and_decode_notification(jwt.encode(payload=notification_dict, key=private_key, algorithm='ES256'))
        self.assertIsInstance(notification.summary.requestIdentifier, UUID)
        self.assertEqual(UUID('efb27071-45a4-4aca-9854-2a1e9146f265'), notification.summary.requestIdentifier)

        notification_dict = json.loads(read_data_from_file('tests/resources/models/signedSummaryNotification.json'))
        notification = _get_cattrs_converter(ResponseBodyV2DecodedPayload).structure(notification_dict, ResponseBodyV2DecodedPayload)
        self.assertEqual(UUID('efb27071-45a4-4aca-9854-2a1e9146f265'), notification.summary.requestIdentifier)

        del notification_dict['summary']['requestIdentifier']
        notification = _get_cattrs_converter(ResponseBodyV2DecodedPayload).structure(notification_dict, ResponseBodyV2DecodedPayload)
        self.assertIsNone(notification.summary.requestIdentifier)

    def test_summary_request_identifier_rejects_non_uuid_value(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        notification_dict = json.loads(read_data_from_file('tests/resources/models/signedSummaryNotification.json'))
        notification_dict['summary']['requestIdentifier'] = 'not-a-uuid'

        with self.assertRaises(VerificationException) as context:
            get_default_signed_data_verifier().verify_and_decode_notification(jwt.encode(payload=notification_dict, key=private_key, algorithm='ES256'))
        self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

        with self.assertRaises(ClassValidationError) as context:
            _get_cattrs_converter(ResponseBodyV2DecodedPayload).structure(notification_dict, ResponseBodyV2DecodedPayload)
        summary_error = context.exception.exceptions[0]
        self.assertIsInstance(summary_error, ClassValidationError)
        self.assertIsInstance(summary_error.exceptions[0], ValueError)

    def test_uuid_fields_reject_non_uuid_values_when_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        verifier = get_default_signed_data_verifier()
        cases = [
            ('JWSTransactionDecodedPayload.appAccountToken', 'tests/resources/models/signedTransaction.json', [], 'appAccountToken', verifier.verify_and_decode_transaction),
            ('JWSRenewalInfoDecodedPayload.appAccountToken', 'tests/resources/models/signedRenewalInfo.json', [], 'appAccountToken', verifier.verify_and_decode_renewal_info),
            ('AppTransaction.deviceVerificationNonce', 'tests/resources/models/appTransaction.json', [], 'deviceVerificationNonce', verifier.verify_and_decode_app_transaction),
            ('DecodedRealtimeRequestBody.requestIdentifier', 'tests/resources/models/decodedRealtimeRequest.json', [], 'requestIdentifier', verifier.verify_and_decode_realtime_request),
            ('Summary.requestIdentifier', 'tests/resources/models/signedSummaryNotification.json', ['summary'], 'requestIdentifier', verifier.verify_and_decode_notification),
        ]
        for name, path, parents, key, decode in cases:
            payload = json.loads(read_data_from_file(path))
            target = payload
            for parent in parents:
                target = target[parent]
            target[key] = 'not-a-uuid'
            with self.subTest(field=name):
                with self.assertRaises(VerificationException) as context:
                    decode(jwt.encode(payload=payload, key=private_key, algorithm='ES256'))
                self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

    def test_external_purchase_token_without_required_field_fails_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        for field in ['externalPurchaseId', 'tokenCreationDate', 'appAppleId', 'bundleId']:
            notification_dict = json.loads(read_data_from_file('tests/resources/models/signedExternalPurchaseTokenNotification.json'))
            del notification_dict['externalPurchaseToken'][field]
            signed_notification = jwt.encode(payload=notification_dict, key=private_key, algorithm='ES256')

            with self.subTest(field=field), self.assertRaises(VerificationException) as context:
                get_default_signed_data_verifier().verify_and_decode_notification(signed_notification)
            self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

    def test_realtime_request_without_required_field_fails_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        for field in ['originalTransactionId', 'appAppleId', 'productId', 'userLocale', 'requestIdentifier', 'environment', 'signedDate']:
            request_dict = json.loads(read_data_from_file('tests/resources/models/decodedRealtimeRequest.json'))
            del request_dict[field]
            signed_realtime_request = jwt.encode(payload=request_dict, key=private_key, algorithm='ES256')

            with self.subTest(field=field), self.assertRaises(VerificationException) as context:
                get_default_signed_data_verifier().verify_and_decode_realtime_request(signed_realtime_request)
            self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

    def test_external_purchase_token_with_null_required_field_fails_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        for field in ['externalPurchaseId', 'tokenCreationDate', 'appAppleId', 'bundleId']:
            notification_dict = json.loads(read_data_from_file('tests/resources/models/signedExternalPurchaseTokenNotification.json'))
            notification_dict['externalPurchaseToken'][field] = None
            signed_notification = jwt.encode(payload=notification_dict, key=private_key, algorithm='ES256')

            with self.subTest(field=field), self.assertRaises(VerificationException) as context:
                get_default_signed_data_verifier().verify_and_decode_notification(signed_notification)
            self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

    def test_realtime_request_with_null_required_field_fails_decoding(self):
        private_key = ec.generate_private_key(ec.SECP256R1()).private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption()).decode()
        for field in ['originalTransactionId', 'appAppleId', 'productId', 'userLocale', 'requestIdentifier', 'environment', 'signedDate']:
            request_dict = json.loads(read_data_from_file('tests/resources/models/decodedRealtimeRequest.json'))
            request_dict[field] = None
            signed_realtime_request = jwt.encode(payload=request_dict, key=private_key, algorithm='ES256')

            with self.subTest(field=field), self.assertRaises(VerificationException) as context:
                get_default_signed_data_verifier().verify_and_decode_realtime_request(signed_realtime_request)
            self.assertEqual(VerificationStatus.VERIFICATION_FAILURE, context.exception.status)

    def test_realtime_request_decoding(self):
        signed_realtime_request = create_signed_data_from_json('tests/resources/models/decodedRealtimeRequest.json')

        signed_data_verifier = get_default_signed_data_verifier()
        request = signed_data_verifier.verify_and_decode_realtime_request(signed_realtime_request)

        self.assertEqual('99371282', request.originalTransactionId)
        self.assertEqual(531412, request.appAppleId)
        self.assertEqual('com.example.product', request.productId)
        self.assertEqual('en-US', request.userLocale)
        self.assertEqual(UUID('3db5c98d-8acf-4e29-831e-8e1f82f9f6e9'), request.requestIdentifier)
        self.assertEqual(Environment.LOCAL_TESTING, request.environment)
        self.assertEqual('LocalTesting', request.rawEnvironment)
        self.assertEqual(1698148900000, request.signedDate)

    def test_rescind_consent_notification_decoding(self):
        signed_notification = create_signed_data_from_json('tests/resources/models/signedRescindConsentNotification.json')

        signed_data_verifier = get_default_signed_data_verifier()

        notification = signed_data_verifier.verify_and_decode_notification(signed_notification)

        self.assertEqual(NotificationTypeV2.RESCIND_CONSENT, notification.notificationType)
        self.assertEqual("RESCIND_CONSENT", notification.rawNotificationType)
        self.assertIsNone(notification.subtype)
        self.assertIsNone(notification.rawSubtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNone(notification.data)
        self.assertIsNone(notification.summary)
        self.assertIsNone(notification.externalPurchaseToken)
        self.assertIsNotNone(notification.appData)
        self.assertEqual(Environment.LOCAL_TESTING, notification.appData.environment)
        self.assertEqual("LocalTesting", notification.appData.rawEnvironment)
        self.assertEqual(41234, notification.appData.appAppleId)
        self.assertEqual("com.example", notification.appData.bundleId)
        self.assertEqual("signed_app_transaction_info_value", notification.appData.signedAppTransactionInfo)

    def test_unclaim_seats_notification_decoding(self):
        signed_notification = create_signed_data_from_json('tests/resources/models/signedUnclaimSeatsNotification.json')

        signed_data_verifier = get_default_signed_data_verifier()

        notification = signed_data_verifier.verify_and_decode_notification(signed_notification)

        self.assertEqual(NotificationTypeV2.UNCLAIM_SEATS, notification.notificationType)
        self.assertEqual("UNCLAIM_SEATS", notification.rawNotificationType)
        self.assertIsNone(notification.subtype)
        self.assertEqual("002e14d5-51f5-4503-b5a8-c3a1af68eb20", notification.notificationUUID)
        self.assertEqual("2.0", notification.version)
        self.assertEqual(1698148900000, notification.signedDate)
        self.assertIsNone(notification.data)
        self.assertIsNone(notification.appData)
        self.assertIsNotNone(notification.unclaimInfo)
        self.assertEqual(41234, notification.unclaimInfo.appAppleId)
        self.assertEqual("com.example", notification.unclaimInfo.bundleId)
        self.assertEqual(Environment.LOCAL_TESTING, notification.unclaimInfo.environment)
        self.assertEqual("LocalTesting", notification.unclaimInfo.rawEnvironment)
        self.assertEqual("12345", notification.unclaimInfo.originalTransactionId)
        self.assertEqual([UUID("8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e"), UUID("1f0e2d3c-4b5a-4968-8776-655443322110")], notification.unclaimInfo.unclaimSeatIds)
