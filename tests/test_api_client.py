# Copyright (c) 2023 Apple Inc. Licensed under MIT License.

from typing import Any, Dict, List, Union
import sys
import unittest
import warnings

from cattrs.errors import ClassValidationError
from requests import Response
from appstoreserverlibrary.api_client import APIError, APIException, AppStoreServerAPIClient, GetTransactionHistoryVersion
from appstoreserverlibrary.models.AccountTenure import AccountTenure
from appstoreserverlibrary.models.AssociateSeatRequest import AssociateSeatRequest
from appstoreserverlibrary.models.ClaimSeatRequest import ClaimSeatRequest
from appstoreserverlibrary.models.AdvancedCommerceEffective import AdvancedCommerceEffective
from appstoreserverlibrary.models.AdvancedCommerceBundleItemsDetailsBundleItem import AdvancedCommerceBundleItemsDetailsBundleItem
from appstoreserverlibrary.models.AdvancedCommerceBundleItemsDetailsItem import AdvancedCommerceBundleItemsDetailsItem
from appstoreserverlibrary.models.AdvancedCommerceBundleItemsDetailsResponse import AdvancedCommerceBundleItemsDetailsResponse
from appstoreserverlibrary.models.AdvancedCommerceChangeMetadataBundleItem import AdvancedCommerceChangeMetadataBundleItem
from appstoreserverlibrary.models.AdvancedCommerceMigrateBundleItem import AdvancedCommerceMigrateBundleItem
from appstoreserverlibrary.models.AdvancedCommercePartner import AdvancedCommercePartner
from appstoreserverlibrary.models.AdvancedCommerceRefundItem import AdvancedCommerceRefundItem
from appstoreserverlibrary.models.AdvancedCommerceSeatPriceTier import AdvancedCommerceSeatPriceTier
from appstoreserverlibrary.models.AdvancedCommerceTransaction import AdvancedCommerceTransaction
from appstoreserverlibrary.models.AdvancedCommerceTransactionsResponse import AdvancedCommerceTransactionsResponse
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionPriceChangeRequestV1 import AdvancedCommerceSubscriptionPriceChangeRequestV1
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionPriceChangeItemV1 import AdvancedCommerceSubscriptionPriceChangeItemV1
from appstoreserverlibrary.models.AdvancedCommerceRequestRefundRequestV1 import AdvancedCommerceRequestRefundRequestV1
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionChangeMetadataRequestV1 import AdvancedCommerceSubscriptionChangeMetadataRequestV1
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionChangeMetadataItemV1 import AdvancedCommerceSubscriptionChangeMetadataItemV1
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionMigrateRequestV1 import AdvancedCommerceSubscriptionMigrateRequestV1
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionMigrateItemV1 import AdvancedCommerceSubscriptionMigrateItemV1
from appstoreserverlibrary.models.AdvancedCommerceRefundReason import AdvancedCommerceRefundReason
from appstoreserverlibrary.models.AdvancedCommerceRefundType import AdvancedCommerceRefundType
from appstoreserverlibrary.models.AdvancedCommerceRequestInfo import AdvancedCommerceRequestInfo
from appstoreserverlibrary.models.AdvancedCommerceRequestRefundItem import AdvancedCommerceRequestRefundItem
from appstoreserverlibrary.models.AdvancedCommerceRequestRefundRequest import AdvancedCommerceRequestRefundRequest
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionCancelRequest import AdvancedCommerceSubscriptionCancelRequest
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionChangeMetadataDescriptors import AdvancedCommerceSubscriptionChangeMetadataDescriptors
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionChangeMetadataItem import AdvancedCommerceSubscriptionChangeMetadataItem
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionChangeMetadataRequest import AdvancedCommerceSubscriptionChangeMetadataRequest
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionMigrateDescriptors import AdvancedCommerceSubscriptionMigrateDescriptors
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionMigrateItem import AdvancedCommerceSubscriptionMigrateItem
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionMigrateRequest import AdvancedCommerceSubscriptionMigrateRequest
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionPriceChangeItem import AdvancedCommerceSubscriptionPriceChangeItem
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionPriceChangeRequest import AdvancedCommerceSubscriptionPriceChangeRequest
from appstoreserverlibrary.models.AdvancedCommerceSubscriptionRevokeRequest import AdvancedCommerceSubscriptionRevokeRequest
from appstoreserverlibrary.models.AutoRenewStatus import AutoRenewStatus
from appstoreserverlibrary.models.ConsumptionRequest import ConsumptionRequest
from appstoreserverlibrary.models.ConsumptionRequestV1 import ConsumptionRequestV1
from appstoreserverlibrary.models.ConsumptionStatus import ConsumptionStatus
from appstoreserverlibrary.models.DeliveryStatus import DeliveryStatus
from appstoreserverlibrary.models.DeliveryStatusV1 import DeliveryStatusV1
from appstoreserverlibrary.models.Environment import Environment
from appstoreserverlibrary.models.ExpirationIntent import ExpirationIntent
from appstoreserverlibrary.models.ExtendReasonCode import ExtendReasonCode
from appstoreserverlibrary.models.ExtendRenewalDateRequest import ExtendRenewalDateRequest
from appstoreserverlibrary.models.GroupEntry import GroupEntry
from appstoreserverlibrary.models.GroupMemberEntry import GroupMemberEntry
from appstoreserverlibrary.models.GroupType import GroupType
from appstoreserverlibrary.models.InAppOwnershipType import InAppOwnershipType
from appstoreserverlibrary.models.LastTransactionsItem import LastTransactionsItem
from appstoreserverlibrary.models.LifetimeDollarsPurchased import LifetimeDollarsPurchased
from appstoreserverlibrary.models.LifetimeDollarsRefunded import LifetimeDollarsRefunded
from appstoreserverlibrary.models.MassExtendRenewalDateRequest import MassExtendRenewalDateRequest
from appstoreserverlibrary.models.NotificationHistoryRequest import NotificationHistoryRequest
from appstoreserverlibrary.models.NotificationHistoryResponseItem import NotificationHistoryResponseItem
from appstoreserverlibrary.models.NotificationTypeV2 import NotificationTypeV2
from appstoreserverlibrary.models.OfferType import OfferType
from appstoreserverlibrary.models.OrderLookupStatus import OrderLookupStatus
from appstoreserverlibrary.models.Platform import Platform
from appstoreserverlibrary.models.PlayTime import PlayTime
from appstoreserverlibrary.models.RefundPreference import RefundPreference
from appstoreserverlibrary.models.RefundPreferenceV1 import RefundPreferenceV1
from appstoreserverlibrary.models.Role import Role
from appstoreserverlibrary.models.RoleEntry import RoleEntry
from appstoreserverlibrary.models.SendAttemptItem import SendAttemptItem
from appstoreserverlibrary.models.SendAttemptResult import SendAttemptResult
from appstoreserverlibrary.models.Status import Status
from appstoreserverlibrary.models.SubscriptionGroupIdentifierItem import SubscriptionGroupIdentifierItem
from appstoreserverlibrary.models.Subtype import Subtype
from appstoreserverlibrary.models.TransactionHistoryRequest import Order, ProductType, TransactionHistoryRequest
from appstoreserverlibrary.models.UpdateAppAccountTokenRequest import UpdateAppAccountTokenRequest
from appstoreserverlibrary.models.UserStatus import UserStatus
from appstoreserverlibrary.models.DefaultConfigurationRequest import DefaultConfigurationRequest
from appstoreserverlibrary.models.HeaderPosition import HeaderPosition
from appstoreserverlibrary.models.ImageSize import ImageSize
from appstoreserverlibrary.models.ImageState import ImageState
from appstoreserverlibrary.models.MessageState import MessageState
from appstoreserverlibrary.models.BulletPoint import BulletPoint
from appstoreserverlibrary.models.PerformanceTestRequest import PerformanceTestRequest
from appstoreserverlibrary.models.PerformanceTestStatus import PerformanceTestStatus
from appstoreserverlibrary.models.RealtimeUrlRequest import RealtimeUrlRequest
from appstoreserverlibrary.models.UploadMessageImage import UploadMessageImage
from appstoreserverlibrary.models.UploadMessageRequestBody import UploadMessageRequestBody
from uuid import UUID

from tests.util import decode_json_from_signed_date, read_data_from_binary_file, read_data_from_file

from io import BytesIO

class APIClientTest(unittest.TestCase):
    def test_extend_renewal_date_for_all_active_subscribers(self):
        client = self.get_client_with_body_from_file('tests/resources/models/extendRenewalDateForAllActiveSubscribersResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/extend/mass',
                                           {}, 
                                           {'extendByDays': 45, 'extendReasonCode': 1, 'requestIdentifier': 'fdf964a4-233b-486c-aac1-97d8d52688ac', 'storefrontCountryCodes': ['USA', 'MEX'], 'productId': 'com.example.productId'})
        
        extend_renewal_date_request = MassExtendRenewalDateRequest(
             extendByDays=45,
             extendReasonCode=ExtendReasonCode.CUSTOMER_SATISFACTION,
             requestIdentifier='fdf964a4-233b-486c-aac1-97d8d52688ac',
             storefrontCountryCodes=['USA', 'MEX'],
             productId='com.example.productId')

        mass_extend_renewal_date_response = client.extend_renewal_date_for_all_active_subscribers(extend_renewal_date_request)

        self.assertIsNotNone(mass_extend_renewal_date_response)
        self.assertEqual('758883e8-151b-47b7-abd0-60c4d804c2f5', mass_extend_renewal_date_response.requestIdentifier)

    def test_extend_subscription_renewal_date(self):
        client = self.get_client_with_body_from_file('tests/resources/models/extendSubscriptionRenewalDateResponse.json',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/extend/4124214',
                                           {},
                                           {'extendByDays': 45, 'extendReasonCode': 1, 'requestIdentifier': 'fdf964a4-233b-486c-aac1-97d8d52688ac'})

        extend_renewal_date_request = ExtendRenewalDateRequest(
             extendByDays=45,
             extendReasonCode=ExtendReasonCode.CUSTOMER_SATISFACTION,
             requestIdentifier='fdf964a4-233b-486c-aac1-97d8d52688ac'
        )

        extend_renewal_date_response = client.extend_subscription_renewal_date('4124214', extend_renewal_date_request)

        self.assertIsNotNone(extend_renewal_date_response)
        self.assertEqual('2312412', extend_renewal_date_response.originalTransactionId)
        self.assertEqual('9993', extend_renewal_date_response.webOrderLineItemId)
        self.assertTrue(extend_renewal_date_response.success)
        self.assertEqual(1698148900000, extend_renewal_date_response.effectiveDate)

    def test_extend_renewal_dates_send_unknown_raw_extend_reason_code(self):
        client = self.get_client_with_body_from_file('tests/resources/models/extendRenewalDateForAllActiveSubscribersResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/extend/mass',
                                           {},
                                           {'extendByDays': 45, 'extendReasonCode': 99, 'requestIdentifier': 'fdf964a4-233b-486c-aac1-97d8d52688ac', 'productId': 'com.example.productId'})

        mass_extend_renewal_date_request = MassExtendRenewalDateRequest(
             extendByDays=45,
             rawExtendReasonCode=99,
             requestIdentifier='fdf964a4-233b-486c-aac1-97d8d52688ac',
             productId='com.example.productId')

        self.assertIsNotNone(client.extend_renewal_date_for_all_active_subscribers(mass_extend_renewal_date_request))

        client = self.get_client_with_body_from_file('tests/resources/models/extendSubscriptionRenewalDateResponse.json',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/extend/4124214',
                                           {},
                                           {'extendByDays': 45, 'extendReasonCode': 99, 'requestIdentifier': 'fdf964a4-233b-486c-aac1-97d8d52688ac'})

        extend_renewal_date_request = ExtendRenewalDateRequest(
             extendByDays=45,
             rawExtendReasonCode=99,
             requestIdentifier='fdf964a4-233b-486c-aac1-97d8d52688ac'
        )

        self.assertIsNotNone(client.extend_subscription_renewal_date('4124214', extend_renewal_date_request))

    def test_get_all_subscription_statuses(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getAllSubscriptionStatusesResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/4321', 
                                           {'status': [2, 1]},
                                           None)

        status_response = client.get_all_subscription_statuses('4321', [Status.EXPIRED, Status.ACTIVE])

        self.assertIsNotNone(status_response)
        self.assertEqual(Environment.LOCAL_TESTING, status_response.environment)
        self.assertEqual('LocalTesting', status_response.rawEnvironment)
        self.assertEqual('com.example', status_response.bundleId)
        self.assertEqual(5454545, status_response.appAppleId)


        expected_body = [
             SubscriptionGroupIdentifierItem(
                subscriptionGroupIdentifier='sub_group_one',
                lastTransactions=[
                    LastTransactionsItem(
                        status=Status.ACTIVE,
                        originalTransactionId='3749183',
                        signedTransactionInfo='signed_transaction_one',
                        signedRenewalInfo='signed_renewal_one'
                    ),
                    LastTransactionsItem(
                        status=Status.REVOKED,
                        originalTransactionId='5314314134',
                        signedTransactionInfo='signed_transaction_two',
                        signedRenewalInfo='signed_renewal_two'
                    )
                ]
            ),
            SubscriptionGroupIdentifierItem(
                 subscriptionGroupIdentifier='sub_group_two',
                 lastTransactions=[
                      LastTransactionsItem(
                           status=Status.EXPIRED,
                           originalTransactionId='3413453',
                           signedTransactionInfo='signed_transaction_three',
                           signedRenewalInfo='signed_renewal_three'
                      )
                 ]
            )
        ]
        self.assertEqual(expected_body, status_response.data)

    def test_get_refund_history(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getRefundHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v2/refund/lookup/555555', 
                                           {'revision': ['revision_input']}, 
                                           None)

        refund_history_response = client.get_refund_history('555555', 'revision_input')

        self.assertIsNotNone(refund_history_response)
        self.assertEqual(['signed_transaction_one', 'signed_transaction_two'], refund_history_response.signedTransactions)
        self.assertEqual('revision_output', refund_history_response.revision)
        self.assertTrue(refund_history_response.hasMore)

    def test_get_status_of_subscription_renewal_date_extensions(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getStatusOfSubscriptionRenewalDateExtensionsResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/subscriptions/extend/mass/20fba8a0-2b80-4a7d-a17f-85c1854727f8/com.example.product', 
                                           {},
                                           None)

        mass_extend_renewal_date_status_response = client.get_status_of_subscription_renewal_date_extensions('com.example.product', '20fba8a0-2b80-4a7d-a17f-85c1854727f8')

        self.assertIsNotNone(mass_extend_renewal_date_status_response)
        self.assertEqual('20fba8a0-2b80-4a7d-a17f-85c1854727f8', mass_extend_renewal_date_status_response.requestIdentifier)
        self.assertTrue(mass_extend_renewal_date_status_response.complete)
        self.assertEqual(1698148900000, mass_extend_renewal_date_status_response.completeDate)
        self.assertEqual(30, mass_extend_renewal_date_status_response.succeededCount)
        self.assertEqual(2, mass_extend_renewal_date_status_response.failedCount)

    def test_get_test_notification_status(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getTestNotificationStatusResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/notifications/test/8cd2974c-f905-492a-bf9a-b2f47c791d19',
                                           {},
                                           None)

        check_test_notification_response = client.get_test_notification_status('8cd2974c-f905-492a-bf9a-b2f47c791d19')

        self.assertIsNotNone(check_test_notification_response)
        self.assertEqual('signed_payload', check_test_notification_response.signedPayload)
        sendAttemptItems = [
                                SendAttemptItem(attemptDate=1698148900000,sendAttemptResult=SendAttemptResult.NO_RESPONSE),
                                SendAttemptItem(attemptDate=1698148950000,sendAttemptResult=SendAttemptResult.SUCCESS)
                            ]
        self.assertEqual(sendAttemptItems, check_test_notification_response.sendAttempts)

    def test_get_notification_history(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getNotificationHistoryResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/notifications/history', 
                                           {'paginationToken': ['a036bc0e-52b8-4bee-82fc-8c24cb6715d6']},
                                           {'startDate': 1698148900000, 'endDate': 1698148950000, 'notificationType': 'SUBSCRIBED', 'notificationSubtype': 'INITIAL_BUY', 'transactionId': '999733843', 'onlyFailures': True})

        notification_history_request = NotificationHistoryRequest(
            startDate=1698148900000,
            endDate=1698148950000,
            notificationType=NotificationTypeV2.SUBSCRIBED,
            notificationSubtype=Subtype.INITIAL_BUY,
            transactionId='999733843',
            onlyFailures=True
        )
        
        notification_history_response = client.get_notification_history('a036bc0e-52b8-4bee-82fc-8c24cb6715d6', notification_history_request)

        self.assertIsNotNone(notification_history_response)
        self.assertEqual('57715481-805a-4283-8499-1c19b5d6b20a', notification_history_response.paginationToken)
        self.assertTrue(notification_history_response.hasMore)
        expected_notification_history = [
             NotificationHistoryResponseItem(sendAttempts=[
                  SendAttemptItem(
                       attemptDate=1698148900000,
                       sendAttemptResult=SendAttemptResult.NO_RESPONSE
                  ),
                  SendAttemptItem(
                       attemptDate=1698148950000,
                       rawSendAttemptResult='SUCCESS'
                  )
             ], signedPayload='signed_payload_one'),
             NotificationHistoryResponseItem(sendAttempts=[
                  SendAttemptItem(
                       attemptDate=1698148800000,
                        sendAttemptResult=SendAttemptResult.CIRCULAR_REDIRECT
                    )
             ], signedPayload='signed_payload_two')
        ]
        self.assertEqual(expected_notification_history, notification_history_response.notificationHistory)

    def test_get_notification_history_sends_unknown_raw_notification_type_and_subtype(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getNotificationHistoryResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/notifications/history',
                                           {},
                                           {'startDate': 1698148900000, 'endDate': 1698148950000, 'notificationType': 'NEW_NOTIFICATION_TYPE', 'notificationSubtype': 'NEW_SUBTYPE'})

        notification_history_request = NotificationHistoryRequest(
            startDate=1698148900000,
            endDate=1698148950000,
            rawNotificationType='NEW_NOTIFICATION_TYPE',
            rawNotificationSubtype='NEW_SUBTYPE'
        )

        self.assertIsNotNone(client.get_notification_history(None, notification_history_request))

    def test_get_transaction_history_v1(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/history/1234', 
                                           {'revision': ['revision_input'],
                                            'startDate': ['123455'],
                                            'endDate': ['123456'],
                                            'productId': ['com.example.1', 'com.example.2'],
                                            'productType': ['CONSUMABLE', 'AUTO_RENEWABLE'],
                                            'sort': ['ASCENDING'],
                                            'subscriptionGroupIdentifier': ['sub_group_id', 'sub_group_id_2'],
                                            'inAppOwnershipType': ['FAMILY_SHARED'],
                                            'revoked': ['false']},
                                            None)

        request = TransactionHistoryRequest(
            sort=Order.ASCENDING,
            productTypes=[ProductType.CONSUMABLE, ProductType.AUTO_RENEWABLE],
            endDate=123456,
            startDate=123455,
            revoked=False,
            inAppOwnershipType=InAppOwnershipType.FAMILY_SHARED,
            productIds=['com.example.1', 'com.example.2'],
            subscriptionGroupIdentifiers=['sub_group_id', 'sub_group_id_2']
        )

        with self.assertWarns(DeprecationWarning):
            history_response = client.get_transaction_history('1234', 'revision_input', request, GetTransactionHistoryVersion.V1)

        self.assertIsNotNone(history_response)
        self.assertEqual('revision_output', history_response.revision)
        self.assertTrue(history_response.hasMore)
        self.assertEqual('com.example', history_response.bundleId)
        self.assertEqual(323232, history_response.appAppleId)
        self.assertEqual(Environment.LOCAL_TESTING, history_response.environment)
        self.assertEqual('LocalTesting', history_response.rawEnvironment)
        self.assertEqual(['signed_transaction_value', 'signed_transaction_value2'], history_response.signedTransactions)

    def test_get_transaction_history_v2(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v2/history/1234', 
                                           {'revision': ['revision_input'],
                                            'startDate': ['123455'],
                                            'endDate': ['123456'],
                                            'productId': ['com.example.1', 'com.example.2'],
                                            'productType': ['CONSUMABLE', 'AUTO_RENEWABLE'],
                                            'sort': ['ASCENDING'],
                                            'subscriptionGroupIdentifier': ['sub_group_id', 'sub_group_id_2'],
                                            'inAppOwnershipType': ['FAMILY_SHARED'],
                                            'revoked': ['false']},
                                            None)

        request = TransactionHistoryRequest(
            sort=Order.ASCENDING,
            productTypes=[ProductType.CONSUMABLE, ProductType.AUTO_RENEWABLE],
            endDate=123456,
            startDate=123455,
            revoked=False,
            inAppOwnershipType=InAppOwnershipType.FAMILY_SHARED,
            productIds=['com.example.1', 'com.example.2'],
            subscriptionGroupIdentifiers=['sub_group_id', 'sub_group_id_2']
        )

        with warnings.catch_warnings(record=True) as caught_warnings:
            warnings.simplefilter('always')
            history_response = client.get_transaction_history('1234', 'revision_input', request, GetTransactionHistoryVersion.V2)
        self.assertEqual([], [w for w in caught_warnings if issubclass(w.category, DeprecationWarning)])

        self.assertIsNotNone(history_response)
        self.assertEqual('revision_output', history_response.revision)
        self.assertTrue(history_response.hasMore)
        self.assertEqual('com.example', history_response.bundleId)
        self.assertEqual(323232, history_response.appAppleId)
        self.assertEqual(Environment.LOCAL_TESTING, history_response.environment)
        self.assertEqual('LocalTesting', history_response.rawEnvironment)
        self.assertEqual(['signed_transaction_value', 'signed_transaction_value2'], history_response.signedTransactions)

    def test_get_transaction_history_default_version(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/history/1234',
                                           {},
                                           None)

        with self.assertWarns(DeprecationWarning):
            history_response = client.get_transaction_history('1234', None, TransactionHistoryRequest())

        self.assertIsNotNone(history_response)
        self.assertEqual('revision_output', history_response.revision)

    def test_get_transaction_history_revoked_true(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v2/history/1234',
                                           {'revoked': ['true']},
                                           None)

        history_response = client.get_transaction_history('1234', None, TransactionHistoryRequest(revoked=True), GetTransactionHistoryVersion.V2)

        self.assertIsNotNone(history_response)
        self.assertEqual('revision_output', history_response.revision)

    def test_get_transaction_history_with_string_version(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v2/history/1234',
                                           {},
                                           None)

        history_response = client.get_transaction_history('1234', None, TransactionHistoryRequest(), 'v2')

        self.assertIsNotNone(history_response)
        self.assertEqual('revision_output', history_response.revision)

    def test_path_parameters_are_percent_encoded(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionInfoResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/transactions/..%2F..%2Fv1%2Fnotifications%2Ftest%3Ffoo%3Dbar%23fragment',
                                           {},
                                           None)

        client.get_transaction_info('../../v1/notifications/test?foo=bar#fragment')

    def test_multiple_path_parameters_are_percent_encoded(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getDefaultMessageResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/default/com.example%2Fproduct/en%20US',
                                           {},
                                           None)

        client.get_default_message('com.example/product', 'en US')

    def test_dot_and_empty_path_parameters_are_rejected(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionInfoResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/transactions/1234',
                                           {},
                                           None)

        for path_parameter in ('..', '.', ''):
            with self.subTest(path_parameter=path_parameter):
                with self.assertRaises(ValueError):
                    client.get_transaction_info(path_parameter)
                with self.assertRaises(ValueError):
                    client.get_default_message('com.example', path_parameter)

    def test_get_transaction_info(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionInfoResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/transactions/1234', 
                                           {},
                                           None)

        transaction_info_response = client.get_transaction_info('1234')

        self.assertIsNotNone(transaction_info_response)
        self.assertEqual('signed_transaction_info_value', transaction_info_response.signedTransactionInfo)

    def test_look_up_order_id(self):
        client = self.get_client_with_body_from_file('tests/resources/models/lookupOrderIdResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/lookup/W002182',
                                           {},
                                           None)

        order_lookup_response = client.look_up_order_id('W002182')

        self.assertIsNotNone(order_lookup_response)
        self.assertEqual(OrderLookupStatus.INVALID, order_lookup_response.status)
        self.assertEqual(1, order_lookup_response.rawStatus)
        self.assertEqual(['signed_transaction_one', 'signed_transaction_two'], order_lookup_response.signedTransactions)

    def test_request_test_notification(self):
        client = self.get_client_with_body_from_file('tests/resources/models/requestTestNotificationResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/notifications/test',
                                           {},
                                           None)

        send_test_notification_response = client.request_test_notification()

        self.assertIsNotNone(send_test_notification_response)
        self.assertEqual('ce3af791-365e-4c60-841b-1674b43c1609', send_test_notification_response.testNotificationToken)

    def test_send_consumption_data(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/transactions/consumption/49571273',
                                           {},
                                           {'customerConsented': True,
                                            'consumptionStatus': 1,
                                            'platform': 2,
                                            'sampleContentProvided': False,
                                            'deliveryStatus': 3,
                                            'appAccountToken': '7389a31a-fb6d-4569-a2a6-db7d85d84813',
                                            'accountTenure': 4,
                                            'playTime': 5,
                                            'lifetimeDollarsRefunded': 6,
                                            'lifetimeDollarsPurchased': 7,
                                            'userStatus': 4,
                                            'refundPreference': 3})

        consumptionRequest = ConsumptionRequestV1(
            customerConsented=True,
            consumptionStatus=ConsumptionStatus.NOT_CONSUMED,
            platform=Platform.NON_APPLE,
            sampleContentProvided=False,
            deliveryStatus=DeliveryStatusV1.DID_NOT_DELIVER_DUE_TO_SERVER_OUTAGE,
            appAccountToken=UUID('7389a31a-fb6d-4569-a2a6-db7d85d84813'),
            accountTenure=AccountTenure.THIRTY_DAYS_TO_NINETY_DAYS,
            playTime=PlayTime.ONE_DAY_TO_FOUR_DAYS,
            lifetimeDollarsRefunded=LifetimeDollarsRefunded.ONE_THOUSAND_DOLLARS_TO_ONE_THOUSAND_NINE_HUNDRED_NINETY_NINE_DOLLARS_AND_NINETY_NINE_CENTS,
            lifetimeDollarsPurchased=LifetimeDollarsPurchased.TWO_THOUSAND_DOLLARS_OR_GREATER,
            userStatus=UserStatus.LIMITED_ACCESS,
            refundPreference=RefundPreferenceV1.NO_PREFERENCE
        )

        client.send_consumption_data('49571273', consumptionRequest)

    def test_send_consumption_information(self):
        client = self.get_client_with_body(b'',
                                    'PUT',
                                    'https://local-testing-base-url/inApps/v2/transactions/consumption/49571273',
                                    {},
                                    {
                                        'customerConsented': True,
                                        'sampleContentProvided': False,
                                        'deliveryStatus': 'DELIVERED',
                                        'consumptionPercentage': 50000,
                                        'refundPreference': 'GRANT_FULL'
                                    })
        consumptionRequest = ConsumptionRequest(
            customerConsented=True,
            sampleContentProvided=False,
            deliveryStatus=DeliveryStatus.DELIVERED,
            consumptionPercentage=50000,
            refundPreference=RefundPreference.GRANT_FULL
        )
    
        client.send_consumption_information('49571273', consumptionRequest)

    def test_api_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiException.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     500)
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(500, e.http_status_code)
            self.assertEqual(5000000, e.raw_api_error)
            self.assertEqual(APIError.GENERAL_INTERNAL, e.api_error)
            self.assertEqual("An unknown error occurred.", e.error_message)
            return
        
        self.assertFalse(True)

    def test_xcode_not_supported_error(self):
        try:
            signing_key = self.get_signing_key()
            AppStoreServerAPIClient(signing_key, 'keyId', 'issuerId', 'com.example', Environment.XCODE)
        except ValueError as e:
            self.assertEqual("Xcode is not a supported environment for an AppStoreServerAPIClient", e.args[0])
            return

        self.assertFalse(True)
    
    def test_api_too_many_requests(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiTooManyRequestsException.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     429)
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(429, e.http_status_code)
            self.assertEqual(4290000, e.raw_api_error)
            self.assertEqual(APIError.RATE_LIMIT_EXCEEDED, e.api_error)
            self.assertEqual("Rate limit exceeded.", e.error_message)
            self.assertIsNone(e.retry_after)
            return

        self.assertFalse(True)

    def test_api_too_many_requests_with_retry_after(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiTooManyRequestsException.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     429,
                                                     response_headers={'Retry-After': '1698148900000'})
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(429, e.http_status_code)
            self.assertEqual(APIError.RATE_LIMIT_EXCEEDED, e.api_error)
            self.assertEqual(1698148900000, e.retry_after)
            self.assertEqual(['1698148900000'], e.headers['retry-after'])
            return

        self.assertFalse(True)

    def test_retry_after_exceeding_integer_conversion_limit(self):
        limit = getattr(sys, 'get_int_max_str_digits', lambda: 0)()
        if not limit:
            self.skipTest('Integer string conversion limit is disabled')
        value = '9' * (limit + 1)
        error = APIException(429, headers={'retry-after': [value]})
        self.assertIsNone(error.retry_after)
        self.assertEqual([value], error.headers['retry-after'])

    def test_api_too_many_requests_with_malformed_retry_after(self):
        for raw_retry_after in ['', ' ', 'not-a-number', '1698148900000.0', '+1698148900000', '-1698148900000', '1_698_148_900_000', '1698148900000abc', 'Wed, 21 Oct 2015 07:28:00 GMT']:
            client = self.get_client_with_body_from_file('tests/resources/models/apiTooManyRequestsException.json',
                                                         'POST',
                                                         'https://local-testing-base-url/inApps/v1/notifications/test',
                                                         {},
                                                         None,
                                                         429,
                                                         response_headers={'Retry-After': raw_retry_after})
            try:
                client.request_test_notification()
                self.assertFalse(True)
            except APIException as e:
                self.assertEqual(429, e.http_status_code)
                self.assertIsNone(e.retry_after)
                self.assertEqual([raw_retry_after], e.headers['retry-after'])

    def test_api_error_with_charset_content_type(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiException.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     500,
                                                     response_headers={'Content-Type': 'application/json; charset=utf-8'})
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(500, e.http_status_code)
            self.assertEqual(5000000, e.raw_api_error)
            self.assertEqual(APIError.GENERAL_INTERNAL, e.api_error)
            self.assertEqual("An unknown error occurred.", e.error_message)
            return

        self.assertFalse(True)

    def test_api_error_with_non_json_content_type(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiException.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     500,
                                                     response_headers={'Content-Type': 'text/plain'})
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(500, e.http_status_code)
            self.assertIsNone(e.raw_api_error)
            self.assertIsNone(e.api_error)
            self.assertIsNone(e.error_message)
            return

        self.assertFalse(True)

    def test_api_error_without_error_message(self):
        client = self.get_client_with_body(b'{"errorCode": 4000006}',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/transactions/1234',
                                           {},
                                           None,
                                           400)
        try:
            client.get_transaction_info('1234')
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000006, e.raw_api_error)
            self.assertEqual(APIError.INVALID_TRANSACTION_ID, e.api_error)
            self.assertIsNone(e.error_message)
            return

        self.assertFalse(True)

    def test_unknown_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/apiUnknownError.json',
                                                     'POST',
                                                     'https://local-testing-base-url/inApps/v1/notifications/test',
                                                     {},
                                                     None,
                                                     400)
        try:
            client.request_test_notification()
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(9990000, e.raw_api_error)
            self.assertIsNone(e.api_error)
            self.assertEqual("Testing error.", e.error_message)
            return
        
        self.assertFalse(True)

    def test_get_transaction_history_with_unknown_environment(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponseWithMalformedEnvironment.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v2/history/1234', 
                                           {'revision': ['revision_input'],
                                            'startDate': ['123455'],
                                            'endDate': ['123456'],
                                            'productId': ['com.example.1', 'com.example.2'],
                                            'productType': ['CONSUMABLE', 'AUTO_RENEWABLE'],
                                            'sort': ['ASCENDING'],
                                            'subscriptionGroupIdentifier': ['sub_group_id', 'sub_group_id_2'],
                                            'inAppOwnershipType': ['FAMILY_SHARED'],
                                            'revoked': ['false']},
                                            None)

        request = TransactionHistoryRequest(
            sort=Order.ASCENDING,
            productTypes=[ProductType.CONSUMABLE, ProductType.AUTO_RENEWABLE],
            endDate=123456,
            startDate=123455,
            revoked=False,
            inAppOwnershipType=InAppOwnershipType.FAMILY_SHARED,
            productIds=['com.example.1', 'com.example.2'],
            subscriptionGroupIdentifiers=['sub_group_id', 'sub_group_id_2']
        )

        history_response = client.get_transaction_history('1234', 'revision_input', request, GetTransactionHistoryVersion.V2)

        self.assertIsNone(history_response.environment)
        self.assertEqual("LocalTestingxxx", history_response.rawEnvironment)

    def test_get_transaction_history_with_malformed_app_apple_id(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionHistoryResponseWithMalformedAppAppleId.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/history/1234', 
                                           {'revision': ['revision_input'],
                                            'startDate': ['123455'],
                                            'endDate': ['123456'],
                                            'productId': ['com.example.1', 'com.example.2'],
                                            'productType': ['CONSUMABLE', 'AUTO_RENEWABLE'],
                                            'sort': ['ASCENDING'],
                                            'subscriptionGroupIdentifier': ['sub_group_id', 'sub_group_id_2'],
                                            'inAppOwnershipType': ['FAMILY_SHARED'],
                                            'revoked': ['false']},
                                            None)

        request = TransactionHistoryRequest(
            sort=Order.ASCENDING,
            productTypes=[ProductType.CONSUMABLE, ProductType.AUTO_RENEWABLE],
            endDate=123456,
            startDate=123455,
            revoked=False,
            inAppOwnershipType=InAppOwnershipType.FAMILY_SHARED,
            productIds=['com.example.1', 'com.example.2'],
            subscriptionGroupIdentifiers=['sub_group_id', 'sub_group_id_2']
        )

        with self.assertWarns(DeprecationWarning):
            with self.assertRaises(Exception) as context:
                client.get_transaction_history('1234', 'revision_input', request)
        self.assertNotIsInstance(context.exception, AssertionError)

    def test_set_app_account_token(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/transactions/49571273/appAccountToken',
                                           {},
                                           {
                                               'appAccountToken': '7389a31a-fb6d-4569-a2a6-db7d85d84813'
                                           })
        update_app_account_token_request = UpdateAppAccountTokenRequest(appAccountToken=UUID('7389A31A-FB6D-4569-A2A6-DB7D85D84813'))
        client.set_app_account_token('49571273', update_app_account_token_request)

    def test_invalid_app_account_token_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/invalidAppAccountTokenUUIDError.json',
                                                     'PUT',
                                                     'https://local-testing-base-url/inApps/v1/transactions/49571273/appAccountToken',
                                                     {},
                                                     None,
                                                     400)
        try:
            client.set_app_account_token('49571273', None)
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000183, e.raw_api_error)
            self.assertEqual(APIError.INVALID_APP_ACCOUNT_TOKEN_UUID, e.api_error)
            self.assertEqual("Invalid request. The app account token field must be a valid UUID.", e.error_message)
            return

        self.assertFalse(True)

    def test_family_transaction_not_supported_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/familyTransactionNotSupportedError.json',
                                                     'PUT',
                                                     'https://local-testing-base-url/inApps/v1/transactions/1234'
                                                     '/appAccountToken',
                                                     {},
                                                     None,
                                                     400)
        try:
            client.set_app_account_token('1234', None)
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000185, e.raw_api_error)
            self.assertEqual(APIError.FAMILY_TRANSACTION_NOT_SUPPORTED, e.api_error)
            self.assertEqual("Invalid request. Family Sharing transactions aren't supported by this endpoint.", e.error_message)
            return

        self.assertFalse(True)

    def test_transaction_id_not_original_transaction_id_error(self):
        client = self.get_client_with_body_from_file(
            'tests/resources/models/transactionIdNotOriginalTransactionId.json',
            'PUT',
            'https://local-testing-base-url/inApps/v1/transactions/1234'
            '/appAccountToken',
            {},
            None,
            400)
        try:
            client.set_app_account_token('1234', None)
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000187, e.raw_api_error)
            self.assertEqual(APIError.TRANSACTION_ID_IS_NOT_ORIGINAL_TRANSACTION_ID, e.api_error)
            self.assertEqual("Invalid request. The transaction ID provided is not an original transaction ID.", e.error_message)
            return

        self.assertFalse(True)


    def test_api_error_one_name_per_code(self):
        expected = {
            4000048: 'APP_TRANSACTION_ID_NOT_SUPPORTED',
            4000183: 'INVALID_APP_ACCOUNT_TOKEN_UUID',
            4000185: 'FAMILY_TRANSACTION_NOT_SUPPORTED',
            4000187: 'TRANSACTION_ID_IS_NOT_ORIGINAL_TRANSACTION_ID',
            4040019: 'APP_TRANSACTION_DOES_NOT_EXIST',
        }
        for code, name in expected.items():
            self.assertEqual(name, APIError(code).name)
            self.assertIs(APIError[name], APIError(code))
            self.assertFalse(hasattr(APIError, name + '_ERROR'))
        names_by_code: Dict[int, List[str]] = {}
        for name, member in APIError.__members__.items():
            names_by_code.setdefault(member.value, []).append(name)
        self.assertEqual({}, {code: names for code, names in names_by_code.items() if len(names) > 1})

    def test_consumption_percentage_out_of_range_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/consumptionPercentageOutOfRangeError.json',
                                                     'PUT',
                                                     'https://local-testing-base-url/inApps/v2/transactions/consumption/49571273',
                                                     {},
                                                     None,
                                                     400)
        try:
            client.send_consumption_information('49571273', None)
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000207, e.raw_api_error)
            self.assertEqual(APIError.CONSUMPTION_PERCENTAGE_OUT_OF_RANGE, e.api_error)
            self.assertEqual("Invalid request. The consumption percentage is outside the valid range.", e.error_message)
            return

        self.assertFalse(True)

    def test_advanced_commerce_subscription_does_not_exist_error(self):
        client = self.get_client_with_body_from_file('tests/resources/models/subscriptionDoesNotExistError.json',
                                                     'POST',
                                                     'https://local-testing-base-url/advancedCommerce/v1/subscription/cancel/4124214',
                                                     {},
                                                     None,
                                                     403)
        try:
            client.cancel_subscription('4124214', None)
        except APIException as e:
            self.assertEqual(403, e.http_status_code)
            self.assertEqual(4030008, e.raw_api_error)
            self.assertEqual(APIError.SUBSCRIPTION_DOES_NOT_EXIST, e.api_error)
            self.assertEqual("The subscription doesn't exist.", e.error_message)
            return

        self.assertFalse(True)

    def test_upload_image(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/image/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           None,
                                           200,
                                           bytes([1, 2, 3]),
                                           'image/png')
        client.upload_image(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), bytes([1, 2, 3]))

    def test_delete_image(self):
        client = self.get_client_with_body(b'',
                                           'DELETE',
                                           'https://local-testing-base-url/inApps/v1/messaging/image/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           None)
        client.delete_image(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'))

    def test_get_image_list(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getImageListResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/image/list',
                                           {},
                                           None)
        response = client.get_image_list()
        self.assertIsNotNone(response)
        self.assertEqual(1, len(response.imageIdentifiers))
        self.assertEqual(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), response.imageIdentifiers[0].imageIdentifier)
        self.assertEqual(ImageState.APPROVED, response.imageIdentifiers[0].imageState)
        self.assertEqual(ImageSize.FULL_SIZE, response.imageIdentifiers[0].imageSize)

    def test_upload_message(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/message/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           {'header': 'Header text', 'body': 'Body text'})
        upload_message_request_body = UploadMessageRequestBody(header='Header text', body='Body text')
        client.upload_message(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), upload_message_request_body)

    def test_upload_message_with_image(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/message/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           {'header': 'Header text', 'body': 'Body text', 'image': {'imageIdentifier': 'b2c3d4e5-f6a7-8901-b2c3-d4e5f6a78901', 'altText': 'Alt text'}})
        image = UploadMessageImage(imageIdentifier=UUID('b2c3d4e5-f6a7-8901-b2c3-d4e5f6a78901'), altText='Alt text')
        upload_message_request_body = UploadMessageRequestBody(header='Header text', body='Body text', image=image)
        client.upload_message(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), upload_message_request_body)

    def test_delete_message(self):
        client = self.get_client_with_body(b'',
                                           'DELETE',
                                           'https://local-testing-base-url/inApps/v1/messaging/message/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           None)
        client.delete_message(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'))

    def test_get_message_list(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getMessageListResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/message/list',
                                           {},
                                           None)
        response = client.get_message_list()
        self.assertIsNotNone(response)
        self.assertEqual(1, len(response.messageIdentifiers))
        self.assertEqual(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), response.messageIdentifiers[0].messageIdentifier)
        self.assertEqual(MessageState.APPROVED, response.messageIdentifiers[0].messageState)

    def test_configure_default_message(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/default/com.example.product/en-US',
                                           {},
                                           {'messageIdentifier': 'a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'})
        default_configuration_request = DefaultConfigurationRequest(messageIdentifier=UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'))
        client.configure_default_message('com.example.product', 'en-US', default_configuration_request)

    def test_delete_default_message(self):
        client = self.get_client_with_body(b'',
                                           'DELETE',
                                           'https://local-testing-base-url/inApps/v1/messaging/default/com.example.product/en-US',
                                           {},
                                           None)
        client.delete_default_message('com.example.product', 'en-US')

    def test_get_default_message(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getDefaultMessageResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/default/com.example.product/en-US',
                                           {},
                                           None)
        response = client.get_default_message('com.example.product', 'en-US')
        self.assertIsNotNone(response)
        self.assertEqual(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), response.messageIdentifier)

    def test_upload_image_with_image_size(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/image/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {'imageSize': ['FULL_SIZE']},
                                           None,
                                           200,
                                           bytes([1, 2, 3]),
                                           'image/png')
        client.upload_image(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), bytes([1, 2, 3]), ImageSize.FULL_SIZE)

    def test_configure_realtime_url(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/realtime/url',
                                           {},
                                           {'realtimeURL': 'https://example.com/realtime'})
        realtime_url_request = RealtimeUrlRequest(realtimeURL='https://example.com/realtime')
        client.configure_realtime_url(realtime_url_request)

    def test_delete_realtime_url(self):
        client = self.get_client_with_body(b'',
                                           'DELETE',
                                           'https://local-testing-base-url/inApps/v1/messaging/realtime/url',
                                           {},
                                           None)
        client.delete_realtime_url()

    def test_get_realtime_url(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getRealtimeUrlResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/realtime/url',
                                           {},
                                           None)
        response = client.get_realtime_url()
        self.assertIsNotNone(response)
        self.assertEqual('https://example.com/realtime', response.realtimeURL)

    def test_get_realtime_url_without_required_field_fails(self):
        client = self.get_client_with_body(b'{}',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/realtime/url',
                                           {},
                                           None)
        with self.assertRaises(ClassValidationError):
            client.get_realtime_url()

    def test_get_realtime_url_with_null_required_field_fails(self):
        client = self.get_client_with_body(b'{"realtimeURL": null}',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/realtime/url',
                                           {},
                                           None)
        with self.assertRaises(ClassValidationError):
            client.get_realtime_url()

    def test_upload_message_with_bullet_points(self):
        client = self.get_client_with_body(b'',
                                           'PUT',
                                           'https://local-testing-base-url/inApps/v1/messaging/message/a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890',
                                           {},
                                           {'header': 'Header text', 'body': 'Body text',
                                            'image': {'imageIdentifier': 'b2c3d4e5-f6a7-8901-b2c3-d4e5f6a78901', 'altText': 'Alt text'},
                                            'headerPosition': 'ABOVE_IMAGE',
                                            'bulletPoints': [{'text': 'Bullet 1', 'imageIdentifier': 'c3d4e5f6-a7b8-9012-c3d4-e5f6a7b89012', 'altText': 'Bullet alt'}]})
        image = UploadMessageImage(imageIdentifier=UUID('b2c3d4e5-f6a7-8901-b2c3-d4e5f6a78901'), altText='Alt text')
        bullet_point = BulletPoint(text='Bullet 1', imageIdentifier=UUID('c3d4e5f6-a7b8-9012-c3d4-e5f6a7b89012'), altText='Bullet alt')
        upload_message_request_body = UploadMessageRequestBody(header='Header text', body='Body text', image=image, headerPosition=HeaderPosition.ABOVE_IMAGE, bulletPoints=[bullet_point])
        client.upload_message(UUID('a1b2c3d4-e5f6-7890-a1b2-c3d4e5f67890'), upload_message_request_body)

    def test_initiate_performance_test(self):
        client = self.get_client_with_body_from_file('tests/resources/models/performanceTestResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/messaging/performanceTest',
                                           {},
                                           {'originalTransactionId': '70000500092808'})
        performance_test_request = PerformanceTestRequest(originalTransactionId='70000500092808')
        response = client.initiate_performance_test(performance_test_request)
        self.assertIsNotNone(response)
        self.assertEqual(UUID('c4b87a1d-2e3f-4a5b-9c6d-7e8f9a0b1c2d'), response.requestId)
        self.assertIsNotNone(response.config)
        self.assertEqual(10, response.config.maxConcurrentRequests)
        self.assertEqual(100, response.config.totalRequests)
        self.assertEqual(60000, response.config.totalDuration)
        self.assertEqual(500, response.config.responseTimeThreshold)
        self.assertEqual(95, response.config.successRateThreshold)

    def test_get_performance_test_results(self):
        client = self.get_client_with_body_from_file('tests/resources/models/performanceTestResultResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/inApps/v1/messaging/performanceTest/result/c4b87a1d-2e3f-4a5b-9c6d-7e8f9a0b1c2d',
                                           {},
                                           None)
        response = client.get_performance_test_results(UUID('C4B87A1D-2E3F-4A5B-9C6D-7E8F9A0B1C2D'))
        self.assertIsNotNone(response)
        self.assertIsNotNone(response.config)
        self.assertEqual(10, response.config.maxConcurrentRequests)
        self.assertEqual(100, response.config.totalRequests)
        self.assertEqual(60000, response.config.totalDuration)
        self.assertEqual(500, response.config.responseTimeThreshold)
        self.assertEqual(95, response.config.successRateThreshold)
        self.assertEqual('https://example.com/retention', response.target)
        self.assertEqual(PerformanceTestStatus.PASS, response.result)
        self.assertEqual('PASS', response.rawResult)
        self.assertEqual(98, response.successRate)
        self.assertEqual(0, response.numPending)
        self.assertIsNotNone(response.responseTimes)
        self.assertEqual(120, response.responseTimes.average)
        self.assertEqual(100, response.responseTimes.p50)
        self.assertEqual(200, response.responseTimes.p90)
        self.assertEqual(250, response.responseTimes.p95)
        self.assertEqual(400, response.responseTimes.p99)
        self.assertEqual({SendAttemptResult.TIMED_OUT: 1, SendAttemptResult.NO_RESPONSE: 1}, response.failures)
        self.assertEqual({'TIMED_OUT': 1, 'NO_RESPONSE': 1}, response.rawFailures)

    def test_get_app_transaction_info_success(self):
        client = self.get_client_with_body_from_file('tests/resources/models/appTransactionInfoResponse.json',
                                            'GET',
                                            'https://local-testing-base-url/inApps/v1/transactions/appTransactions/1234',
                                            {},
                                            None)

        app_transaction_info_response = client.get_app_transaction_info('1234')

        self.assertIsNotNone(app_transaction_info_response)
        self.assertEqual('signed_app_transaction_info_value', app_transaction_info_response.signedAppTransactionInfo)

    def test_get_app_transaction_info_invalid_transaction_id(self):
        client = self.get_client_with_body_from_file('tests/resources/models/invalidTransactionIdError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/inApps/v1/transactions/appTransactions/invalid_id',
                                                      {},
                                                      None,
                                                      400)
        try:
            client.get_app_transaction_info('invalid_id')
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000006, e.raw_api_error)
            self.assertEqual(APIError.INVALID_TRANSACTION_ID, e.api_error)
            self.assertEqual("Invalid transaction id.", e.error_message)
            return
        self.assertFalse(True)

    def test_get_app_transaction_info_app_transaction_does_not_exist(self):
        client = self.get_client_with_body_from_file('tests/resources/models/appTransactionDoesNotExistError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/inApps/v1/transactions/appTransactions/nonexistent_id',
                                                      {},
                                                      None,
                                                      404)
        try:
            client.get_app_transaction_info('nonexistent_id')
        except APIException as e:
             self.assertEqual(404, e.http_status_code)
             self.assertEqual(4040019, e.raw_api_error)
             self.assertEqual(APIError.APP_TRANSACTION_DOES_NOT_EXIST, e.api_error)
             self.assertEqual("No AppTransaction exists for the customer.", e.error_message)
             return

        self.assertFalse(True)

    def test_get_app_transaction_info_transaction_id_not_found(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionIdNotFoundError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/inApps/v1/transactions/appTransactions/not_found_id',
                                                      {},
                                                      None,
                                                      404)
        try:
            client.get_app_transaction_info('not_found_id')
        except APIException as e:
            self.assertEqual(404, e.http_status_code)
            self.assertEqual(4040010, e.raw_api_error)
            self.assertEqual(APIError.TRANSACTION_ID_NOT_FOUND, e.api_error)
            self.assertEqual("Transaction id not found.", e.error_message)
            return

        self.assertFalse(True)

    def test_finish_transaction(self):
        client = self.get_client_with_body(b'',
                                           'POST',
                                           'https://local-testing-base-url/inApps/v1/transactions/1234/finish',
                                           {},
                                           None)
        client.finish_transaction('1234')

    def test_change_subscription_price_v1(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceSubscriptionPriceChangeResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/subscription/changePrice/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '7c80bb86-f892-4b21-a919-1357811d6c4f'}, 'items': [{'SKU': 'AD_FREE_1M', 'price': 12990, 'dependentSKUs': ['ADVANCED_FEATURES_1M']}], 'currency': 'USD', 'storefront': 'USA'})

        subscription_price_change_request = AdvancedCommerceSubscriptionPriceChangeRequestV1(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('7c80bb86-f892-4b21-a919-1357811d6c4f')),
            items=[AdvancedCommerceSubscriptionPriceChangeItemV1(SKU='AD_FREE_1M', price=12990, dependentSKUs=['ADVANCED_FEATURES_1M'])],
            currency='USD',
            storefront='USA'
        )

        response = client.change_subscription_price_v1('4124214', subscription_price_change_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_renewal_info', response.signedRenewalInfo)
        self.assertEqual('signed_transaction_info', response.signedTransactionInfo)

    def test_change_subscription_price(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceTransactionsResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v2/subscription/changePrice/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '7c80bb86-f892-4b21-a919-1357811d6c4f'}, 'items': [{'SKU': 'AD_FREE_1M', 'seatPriceTiers': [{'price': 12990, 'maximumSeatQuantity': 5}, {'price': 9990}]}], 'currency': 'USD', 'storefront': 'USA'})

        subscription_price_change_request = AdvancedCommerceSubscriptionPriceChangeRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('7c80bb86-f892-4b21-a919-1357811d6c4f')),
            items=[AdvancedCommerceSubscriptionPriceChangeItem(SKU='AD_FREE_1M', seatPriceTiers=[
                AdvancedCommerceSeatPriceTier(price=12990, maximumSeatQuantity=5),
                AdvancedCommerceSeatPriceTier(price=9990)
            ])],
            currency='USD',
            storefront='USA'
        )

        response = client.change_subscription_price('4124214', subscription_price_change_request)

        self.assert_transactions_response(response)

    def test_cancel_subscription(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceSubscriptionCancelResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/subscription/cancel/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'storefront': 'USA'})

        subscription_cancel_request = AdvancedCommerceSubscriptionCancelRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            storefront='USA'
        )

        response = client.cancel_subscription('4124214', subscription_cancel_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_renewal_info', response.signedRenewalInfo)
        self.assertEqual('signed_transaction_info', response.signedTransactionInfo)

    def test_revoke_subscription(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceSubscriptionRevokeResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/subscription/revoke/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'refundRiskingPreference': True, 'refundType': 'PRORATED', 'refundReason': 'UNINTENDED_PURCHASE', 'storefront': 'USA'})

        subscription_revoke_request = AdvancedCommerceSubscriptionRevokeRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            refundRiskingPreference=True,
            refundType=AdvancedCommerceRefundType.PRORATED,
            refundReason=AdvancedCommerceRefundReason.UNINTENDED_PURCHASE,
            storefront='USA'
        )

        response = client.revoke_subscription('4124214', subscription_revoke_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_renewal_info', response.signedRenewalInfo)
        self.assertEqual('signed_transaction_info', response.signedTransactionInfo)

    def test_request_transaction_refund_v1(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceRequestRefundResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/transaction/requestRefund/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'items': [{'SKU': 'AD_FREE_1M', 'revoke': True, 'refundReason': 'UNSATISFIED_WITH_PURCHASE', 'refundType': 'FULL'}], 'refundRiskingPreference': True, 'currency': 'USD', 'storefront': 'USA'})

        request_refund_request = AdvancedCommerceRequestRefundRequestV1(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            items=[AdvancedCommerceRequestRefundItem(
                SKU='AD_FREE_1M',
                revoke=True,
                refundReason=AdvancedCommerceRefundReason.UNSATISFIED_WITH_PURCHASE,
                refundType=AdvancedCommerceRefundType.FULL
            )],
            refundRiskingPreference=True,
            currency='USD',
            storefront='USA'
        )

        response = client.request_transaction_refund_v1('4124214', request_refund_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_transaction_info_value', response.signedTransactionInfo)

    def test_request_transaction_refund(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceTransactionsResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v2/transaction/requestRefund/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'refundItem': {'SKU': 'AD_FREE_1M', 'refundReason': 'UNSATISFIED_WITH_PURCHASE', 'refundType': 'CUSTOM', 'revoke': False, 'refundAmount': 500}, 'currency': 'USD', 'refundRiskingPreference': True, 'storefront': 'USA'})

        request_refund_request = AdvancedCommerceRequestRefundRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            refundItem=AdvancedCommerceRefundItem(
                SKU='AD_FREE_1M',
                refundReason=AdvancedCommerceRefundReason.UNSATISFIED_WITH_PURCHASE,
                refundType=AdvancedCommerceRefundType.CUSTOM,
                revoke=False,
                refundAmount=500
            ),
            currency='USD',
            refundRiskingPreference=True,
            storefront='USA'
        )

        response = client.request_transaction_refund('4124214', request_refund_request)

        self.assert_transactions_response(response)

    def test_request_transaction_refund_v1_with_signed_renewal_info(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceRequestRefundResponseWithSignedRenewalInfo.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/transaction/requestRefund/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'items': [{'SKU': 'AD_FREE_1M', 'revoke': True, 'refundReason': 'UNSATISFIED_WITH_PURCHASE', 'refundType': 'FULL'}], 'refundRiskingPreference': True, 'currency': 'USD', 'storefront': 'USA'})

        request_refund_request = AdvancedCommerceRequestRefundRequestV1(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            items=[AdvancedCommerceRequestRefundItem(
                SKU='AD_FREE_1M',
                revoke=True,
                refundReason=AdvancedCommerceRefundReason.UNSATISFIED_WITH_PURCHASE,
                refundType=AdvancedCommerceRefundType.FULL
            )],
            refundRiskingPreference=True,
            currency='USD',
            storefront='USA'
        )

        response = client.request_transaction_refund_v1('4124214', request_refund_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_transaction_info_value', response.signedTransactionInfo)
        self.assertEqual('signed_renewal_info_value', response.signedRenewalInfo)

    def test_change_subscription_metadata_v1(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceSubscriptionChangeMetadataResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/subscription/changeMetadata/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'descriptors': {'effective': 'NEXT_BILL_CYCLE', 'description': 'Remove ads and unlock advanced features.', 'displayName': 'Ad-free package'}, 'items': [{'currentSKU': 'AD_FREE_1M', 'effective': 'NEXT_BILL_CYCLE', 'SKU': 'AD_FREE_1M_V2'}], 'storefront': 'USA', 'taxCode': 'C003-00-1'})

        subscription_change_metadata_request = AdvancedCommerceSubscriptionChangeMetadataRequestV1(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            descriptors=AdvancedCommerceSubscriptionChangeMetadataDescriptors(
                effective=AdvancedCommerceEffective.NEXT_BILL_CYCLE,
                description='Remove ads and unlock advanced features.',
                displayName='Ad-free package'
            ),
            items=[AdvancedCommerceSubscriptionChangeMetadataItemV1(
                currentSKU='AD_FREE_1M',
                effective=AdvancedCommerceEffective.NEXT_BILL_CYCLE,
                SKU='AD_FREE_1M_V2'
            )],
            storefront='USA',
            taxCode='C003-00-1'
        )

        response = client.change_subscription_metadata_v1('4124214', subscription_change_metadata_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_renewal_info', response.signedRenewalInfo)
        self.assertEqual('signed_transaction_info', response.signedTransactionInfo)

    def test_change_subscription_metadata(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceTransactionsResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v2/subscription/changeMetadata/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'effective': 'NEXT_BILL_CYCLE', 'displayName': 'Ad-free package', 'items': [{'currentSKU': 'AD_FREE_1M', 'SKU': 'AD_FREE_1M_V2', 'bundleItems': [{'currentSKU': 'AD_FREE_ITEM', 'SKU': 'AD_FREE_ITEM_V2', 'displayName': 'Ad-free item'}], 'partners': [{'id': 'partner_1', 'name': 'Partner One'}]}], 'storefront': 'USA'})

        subscription_change_metadata_request = AdvancedCommerceSubscriptionChangeMetadataRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            effective=AdvancedCommerceEffective.NEXT_BILL_CYCLE,
            displayName='Ad-free package',
            items=[AdvancedCommerceSubscriptionChangeMetadataItem(
                currentSKU='AD_FREE_1M',
                SKU='AD_FREE_1M_V2',
                bundleItems=[AdvancedCommerceChangeMetadataBundleItem(currentSKU='AD_FREE_ITEM', SKU='AD_FREE_ITEM_V2', displayName='Ad-free item')],
                partners=[AdvancedCommercePartner(id='partner_1', name='Partner One')]
            )],
            storefront='USA'
        )

        response = client.change_subscription_metadata('4124214', subscription_change_metadata_request)

        self.assert_transactions_response(response)

    def test_migrate_subscription_to_advanced_commerce_api_v1(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceSubscriptionMigrateResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v1/subscription/migrate/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'descriptors': {'description': 'Remove ads and unlock advanced features.', 'displayName': 'Ad-free package'}, 'items': [{'SKU': 'AD_FREE_1M', 'description': 'Remove ads for the service.', 'displayName': 'Ad-free monthly plan'}], 'targetProductId': 'com.example.base', 'taxCode': 'C003-00-1', 'storefront': 'USA'})

        subscription_migrate_request = AdvancedCommerceSubscriptionMigrateRequestV1(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            descriptors=AdvancedCommerceSubscriptionMigrateDescriptors(
                description='Remove ads and unlock advanced features.',
                displayName='Ad-free package'
            ),
            items=[AdvancedCommerceSubscriptionMigrateItemV1(
                SKU='AD_FREE_1M',
                description='Remove ads for the service.',
                displayName='Ad-free monthly plan'
            )],
            targetProductId='com.example.base',
            taxCode='C003-00-1',
            storefront='USA'
        )

        response = client.migrate_subscription_to_advanced_commerce_api_v1('4124214', subscription_migrate_request)

        self.assertIsNotNone(response)
        self.assertEqual('signed_renewal_info_value', response.signedRenewalInfo)
        self.assertEqual('signed_transaction_info_value', response.signedTransactionInfo)

    def test_migrate_subscription_to_advanced_commerce_api(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceTransactionsResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/advancedCommerce/v2/subscription/migrate/4124214',
                                           {},
                                           {'requestInfo': {'requestReferenceId': '932c6903-0ab8-4469-9f21-015f6fab013c'}, 'items': [{'SKU': 'BUNDLE_1M', 'description': 'Remove ads and unlock advanced features.', 'displayName': 'Ad-free bundle', 'bundleItems': [{'SKU': 'AD_FREE_1M', 'description': 'Remove ads for the service.', 'displayName': 'Ad-free plan', 'price': 4990}, {'SKU': 'ADVANCED_1M', 'description': 'Unlock advanced features.', 'displayName': 'Advanced plan', 'price': 2990, 'taxCode': 'C003-00-1'}]}], 'targetProductId': 'com.example.base', 'taxCode': 'C003-00-1', 'description': 'Remove ads and unlock advanced features.', 'displayName': 'Ad-free package', 'storefront': 'USA'})

        subscription_migrate_request = AdvancedCommerceSubscriptionMigrateRequest(
            requestInfo=AdvancedCommerceRequestInfo(requestReferenceId=UUID('932c6903-0ab8-4469-9f21-015f6fab013c')),
            items=[AdvancedCommerceSubscriptionMigrateItem(
                SKU='BUNDLE_1M',
                description='Remove ads and unlock advanced features.',
                displayName='Ad-free bundle',
                bundleItems=[
                    AdvancedCommerceMigrateBundleItem(SKU='AD_FREE_1M', description='Remove ads for the service.', displayName='Ad-free plan', price=4990),
                    AdvancedCommerceMigrateBundleItem(SKU='ADVANCED_1M', description='Unlock advanced features.', displayName='Advanced plan', price=2990, taxCode='C003-00-1')
                ]
            )],
            targetProductId='com.example.base',
            taxCode='C003-00-1',
            description='Remove ads and unlock advanced features.',
            displayName='Ad-free package',
            storefront='USA'
        )

        response = client.migrate_subscription_to_advanced_commerce_api('4124214', subscription_migrate_request)

        self.assert_transactions_response(response)

    def test_get_bundle_items_details(self):
        client = self.get_client_with_body_from_file('tests/resources/models/advancedCommerceBundleItemsDetailsResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/advancedCommerce/v2/bundleItems/details/4124214',
                                           {},
                                           None)

        response = client.get_bundle_items_details('4124214')

        self.assertEqual(AdvancedCommerceBundleItemsDetailsResponse(items=[
            AdvancedCommerceBundleItemsDetailsItem(SKU='BUNDLE_1M', isUnbundleable=True, bundleItems=[
                AdvancedCommerceBundleItemsDetailsBundleItem(SKU='AD_FREE_1M', description='Remove ads for the service.', displayName='Ad-free plan', price=4990, taxCode='C003-00-1', appAppleId=1234567890, appleProductId='com.example.adfree'),
                AdvancedCommerceBundleItemsDetailsBundleItem(SKU='ADVANCED_1M', description='Unlock advanced features.', displayName='Advanced plan', price=2990, taxCode='C003-00-1')
            ])
        ]), response)

    def test_get_customer_groups(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getCustomerGroupsResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/groups/v1/currentGroups/1234',
                                           {},
                                           None)

        response = client.get_customer_groups('1234')

        self.assertIsNotNone(response)
        expected_groups = [
            GroupEntry(
                groupId='900000000000000000',
                groupType=GroupType.ORGANIZATION,
                roles=[
                    RoleEntry(productId='example.productId.one', role=Role.ADMIN),
                    RoleEntry(productId='example.productId.two', rawRole='NONE')
                ]
            ),
            GroupEntry(
                groupId='900000000000000001',
                groupType=GroupType.CONSUMER
            )
        ]
        self.assertEqual(expected_groups, response.groups)
        self.assertEqual('ORGANIZATION', response.groups[0].rawGroupType)
        self.assertEqual(Role.NONE, response.groups[0].roles[1].role)
        self.assertEqual('ADMIN', response.groups[0].roles[0].rawRole)
        self.assertIsNone(response.groups[1].roles)

    def test_get_customer_groups_with_unknown_values(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getCustomerGroupsResponseWithUnknownValues.json',
                                           'GET',
                                           'https://local-testing-base-url/groups/v1/currentGroups/1234',
                                           {},
                                           None)

        response = client.get_customer_groups('1234')

        self.assertIsNotNone(response)
        self.assertEqual(1, len(response.groups))
        self.assertEqual('900000000000000000', response.groups[0].groupId)
        self.assertIsNone(response.groups[0].groupType)
        self.assertEqual('UNKNOWN_GROUP_TYPE', response.groups[0].rawGroupType)
        self.assertEqual(1, len(response.groups[0].roles))
        self.assertEqual('example.productId.one', response.groups[0].roles[0].productId)
        self.assertIsNone(response.groups[0].roles[0].role)
        self.assertEqual('UNKNOWN_ROLE', response.groups[0].roles[0].rawRole)

    def test_get_customer_groups_transaction_id_not_found(self):
        client = self.get_client_with_body_from_file('tests/resources/models/transactionIdNotFoundError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/groups/v1/currentGroups/not_found_id',
                                                      {},
                                                      None,
                                                      404)
        try:
            client.get_customer_groups('not_found_id')
        except APIException as e:
            self.assertEqual(404, e.http_status_code)
            self.assertEqual(4040010, e.raw_api_error)
            self.assertEqual(APIError.TRANSACTION_ID_NOT_FOUND, e.api_error)
            self.assertEqual("Transaction id not found.", e.error_message)
            return

        self.assertFalse(True)

    def test_get_group_members(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getGroupMembersResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/groups/v1/group/900000000000000000',
                                           {'paginationToken': ['pagination_token_input'], 'limit': ['50']},
                                           None)

        response = client.get_group_members('900000000000000000', 'pagination_token_input', 50)

        self.assertIsNotNone(response)
        expected_members = [
            GroupMemberEntry(appTransactionId='700000000000000000'),
            GroupMemberEntry(appTransactionId='700000000000000001')
        ]
        self.assertEqual(expected_members, response.members)
        self.assertEqual('pagination_token_output', response.paginationToken)
        self.assertTrue(response.hasMore)

    def test_get_group_members_without_optional_parameters(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getGroupMembersResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/groups/v1/group/900000000000000000',
                                           {},
                                           None)

        response = client.get_group_members('900000000000000000')

        self.assertIsNotNone(response)
        self.assertEqual(2, len(response.members))
        self.assertEqual('700000000000000000', response.members[0].appTransactionId)

    def test_get_group_members_group_not_found(self):
        client = self.get_client_with_body_from_file('tests/resources/models/groupNotFoundError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/groups/v1/group/900000000000000000',
                                                      {},
                                                      None,
                                                      404)
        try:
            client.get_group_members('900000000000000000')
        except APIException as e:
            self.assertEqual(404, e.http_status_code)
            self.assertEqual(4040022, e.raw_api_error)
            self.assertEqual(APIError.GROUP_NOT_FOUND, e.api_error)
            self.assertEqual("Group not found.", e.error_message)
            return

        self.assertFalse(True)

    def test_get_group_members_invalid_group_id(self):
        client = self.get_client_with_body_from_file('tests/resources/models/invalidGroupIdError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/groups/v1/group/invalid_id',
                                                      {},
                                                      None,
                                                      400)
        try:
            client.get_group_members('invalid_id')
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000225, e.raw_api_error)
            self.assertEqual(APIError.INVALID_GROUP_ID, e.api_error)
            self.assertEqual("Invalid request. The group ID is invalid.", e.error_message)
            return

        self.assertFalse(True)

    def test_get_group_members_invalid_limit(self):
        client = self.get_client_with_body_from_file('tests/resources/models/invalidLimitError.json',
                                                      'GET',
                                                      'https://local-testing-base-url/groups/v1/group/900000000000000000',
                                                      {'limit': ['101']},
                                                      None,
                                                      400)
        try:
            client.get_group_members('900000000000000000', limit=101)
        except APIException as e:
            self.assertEqual(400, e.http_status_code)
            self.assertEqual(4000004, e.raw_api_error)
            self.assertEqual(APIError.INVALID_LIMIT, e.api_error)
            self.assertEqual("Invalid request limit.", e.error_message)
            return

        self.assertFalse(True)


    def test_get_seat_info(self):
        client = self.get_client_with_body_from_file('tests/resources/models/getSeatInfoResponse.json',
                                           'GET',
                                           'https://local-testing-base-url/groups/v1/transactions/1234/seats',
                                           {},
                                           None)

        response = client.get_seat_info('1234')

        self.assertIsNotNone(response)
        self.assertEqual(6, response.totalSeatCount)
        self.assertEqual(2, response.availableSeatCount)
        self.assertEqual([UUID('8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e'), UUID('1f0e2d3c-4b5a-4968-8776-655443322110')], response.assignedSeatClaimIds)

    def test_claim_seat(self):
        client = self.get_client_with_body_from_file('tests/resources/models/claimSeatResponse.json',
                                           'POST',
                                           'https://local-testing-base-url/groups/v1/transactions/1234/seats',
                                           {},
                                           {'requestIdentifier': 'request-identifier', 'appTransactionId': '71134'})

        response = client.claim_seat('1234', ClaimSeatRequest(requestIdentifier='request-identifier', appTransactionId='71134'))

        self.assertIsNotNone(response)
        self.assertEqual(UUID('8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e'), response.seatClaimId)

    def test_unclaim_seat(self):
        client = self.get_client_with_body(b'',
                                           'DELETE',
                                           'https://local-testing-base-url/groups/v1/transactions/1234/seats/8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e',
                                           {},
                                           None)
        client.unclaim_seat('1234', UUID('8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e'))

    def test_associate_seat(self):
        client = self.get_client_with_body(b'',
                                           'POST',
                                           'https://local-testing-base-url/groups/v1/transactions/1234/seats/8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e/associate',
                                           {},
                                           {'appTransactionId': '71134'})
        client.associate_seat('1234', UUID('8b2c4c4b-3a6f-4e1b-9d8e-6f0a1b2c3d4e'), AssociateSeatRequest(appTransactionId='71134'))

    def assert_transactions_response(self, response):
        self.assertEqual(AdvancedCommerceTransactionsResponse(
            signedTransactionInfo='signed_transaction_info',
            signedRenewalInfo='signed_renewal_info',
            transactions=[
                AdvancedCommerceTransaction(signedTransactionInfo='signed_bundle_item_transaction_info', signedRenewalInfo='signed_bundle_item_renewal_info'),
                AdvancedCommerceTransaction(signedTransactionInfo='signed_one_time_charge_transaction_info')
            ]
        ), response)

    def get_signing_key(self):
        return read_data_from_binary_file('tests/resources/certs/testSigningKey.p8')

    def get_client_with_body(self, body: str, expected_method: str, expected_url: str, expected_params: Dict[str, Union[str, List[str]]], expected_json: Dict[str, Any], status_code: int = 200, expected_data: bytes = None, expected_content_type: str = None, response_headers: Dict[str, str] = None):
        signing_key = self.get_signing_key()
        client = AppStoreServerAPIClient(signing_key, 'keyId', 'issuerId', 'com.example', Environment.LOCAL_TESTING)
        def fake_execute_and_validate_inputs(method: bytes, url: str, params: Dict[str, Union[str, List[str]]], headers: Dict[str, str], json: Dict[str, Any], data: bytes):
            self.assertEqual(expected_method, method)
            self.assertEqual(expected_url, url)
            self.assertEqual(expected_params, params)
            self.assertTrue(headers['User-Agent'].startswith('app-store-server-library/python'))
            self.assertTrue(headers['Authorization'].startswith('Bearer '))
            self.assertEqual('application/json', headers['Accept'])
            decoded_jwt = decode_json_from_signed_date(headers['Authorization'][7:])
            self.assertEqual('appstoreconnect-v1', decoded_jwt['payload']['aud'])
            self.assertEqual('issuerId', decoded_jwt['payload']['iss'])
            self.assertEqual('keyId', decoded_jwt['header']['kid'])
            self.assertEqual('com.example', decoded_jwt['payload']['bid'])
            self.assertIsInstance(decoded_jwt['payload']['iat'], int)
            self.assertIsInstance(decoded_jwt['payload']['exp'], int)
            self.assertEqual(300, decoded_jwt['payload']['exp'] - decoded_jwt['payload']['iat'])

            # Content-specific validation
            if expected_data is not None:
                self.assertEqual(['User-Agent', 'Authorization', 'Accept', 'Content-Type'], list(headers.keys()))
                self.assertEqual(expected_content_type, headers['Content-Type'])
                self.assertIsNone(json)
                self.assertEqual(expected_data, data)
            else:
                self.assertEqual(['User-Agent', 'Authorization', 'Accept'], list(headers.keys()))
                self.assertEqual(expected_json, json)

            response = Response()
            response.status_code = status_code
            response.raw = BytesIO(body)
            response.headers['Content-Type'] = 'application/json'
            if response_headers is not None:
                response.headers.update(response_headers)
            return response

        client._execute_request = fake_execute_and_validate_inputs
        return client

    def get_client_with_body_from_file(self, path: str, expected_method: str, expected_url: str, expected_params: Dict[str, Union[str, List[str]]], expected_json: Dict[str, Any], status_code: int = 200, response_headers: Dict[str, str] = None):
        body = read_data_from_binary_file(path)
        return self.get_client_with_body(body, expected_method, expected_url, expected_params, expected_json, status_code, response_headers=response_headers)
