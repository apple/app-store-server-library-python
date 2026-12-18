# Changelog

## Version 4.0.0
- Add URLs to the package metadata [https://github.com/apple/app-store-server-library-python/pull/193] from @Tenzer
- Add the Retry-After header value to API exceptions [https://github.com/apple/app-store-server-library-python/pull/211]
- Incorporate changes for App Store Server Notifications v2.17 [https://github.com/apple/app-store-server-library-python/pull/210]
- Add Advanced Commerce API client calls [https://github.com/apple/app-store-server-library-python/pull/213]
- Incorporate changes for App Store Server API v1.22, and align the models with the documentation [https://github.com/apple/app-store-server-library-python/pull/218]
  - Fields the documentation marks as required are now required: omitting one raises TypeError, None raises ValueError, and decoding fails when a required field is missing or null, which is a breaking change
  - Model constructors take keyword arguments only, which is a breaking change
  - The deprecated *_ERROR aliases of APIError and the unused FirstSendAttemptResult are removed, which is a breaking change
  - UUID fields such as appAccountToken and PerformanceTestResponse.requestId are typed uuid.UUID, and get_performance_test_results takes a UUID, which is a breaking change
  - Documented limits are checked when a request is built and when a response is decoded
  - ReceiptUtility raises ValueError for a malformed transaction receipt instead of returning None
  - Path parameters are percent-encoded, and an empty, "." or ".." value is rejected before the request is sent
- Incorporate changes for App Store Server API v1.23 through v1.25, Advanced Commerce API v1.3 and Retention Messaging API v1.6 [https://github.com/apple/app-store-server-library-python/pull/223] from @riyazpanjwani
  - The Advanced Commerce API models use the V2 shapes under their existing names, the V1 shapes are new ...V1 types, and the V1 client calls are new ..._v1 methods, which is a breaking change
- Incorporate changes for App Store Server API v1.26, Retention Messaging API v1.7 and new Advanced Commerce API error codes [https://github.com/apple/app-store-server-library-python/pull/225]
  - Optional lists may be empty, and lists reject None elements
  - Enum members follow the order of the documentation in ImageSize, NotificationTypeV2, RevocationReason, SendAttemptResult and Subtype

## Version 3.1.2
- Support validity with SKEW checking with cryptography 43 methods [https://github.com/apple/app-store-server-library-python/pull/197]

## Version 3.1.1
- Fix inclusion of static fields in new Advanced Commerce API types [https://github.com/apple/app-store-server-library-python/pull/194]

## Version 3.1.0
- Incorporate changes for Advanced Commerce API, Retention Messaging API 1.5 and App Store Server API v1.21 [https://github.com/apple/app-store-server-library-python/pull/188] [https://github.com/apple/app-store-server-library-python/pull/189] from @riyazpanjwani
- Incorporate changes for App Store Server API v1.20 [https://github.com/apple/app-store-server-library-python/pull/191] from @riyazpanjwani
- Incorporate changes for Retention Messaging API v1.3 and 1.4 [https://github.com/apple/app-store-server-library-python/pull/186]
- Fix deliveryStatus not being included in consumption information [https://github.com/apple/app-store-server-library-python/pull/184] from @ohadbenita

## Version 3.0.0
- Incorporate changes for App Store Server API v1.19 [https://github.com/apple/app-store-server-library-python/pull/172] from @riyazpanjwani
  - This changes ConsumptionRequest and several dependent types to the V2 variant, while the V1 version was created as a new type, to align with documentation, which is a breaking change

## Version 2.0.0
- Support Retention Messaging API [https://github.com/apple/app-store-server-library-python/pull/160]
  - This changes internal details of BaseAppStoreServerAPIClient, which is a breaking change for subclassing clients
- Incorporate changes for App Store Server API v1.17 [https://github.com/apple/app-store-server-library-python/pull/162] from @riyazpanjwani
- Add a new VerificationStatus case for retryable OCSP network failures [https://github.com/apple/app-store-server-library-python/pull/163]
- Add timeout to the AppStoreServerAPIClient [https://github.com/apple/app-store-server-library-python/pull/164]
- Incorporate changes for App Store Server API v1.18 [https://github.com/apple/app-store-server-library-python/pull/166] from @izanger
  - This changes OfferType's case SUBSCRIPTION_OFFER_CODE to OFFER_CODE, which is a breaking change

## Version 1.9.0
- Incorporate changes for App Store Server API v1.16 [https://github.com/apple/app-store-server-library-python/pull/141] from @riyazpanjwani
- Fix SyntaxWarning in regex pattern string [https://github.com/apple/app-store-server-library-python/pull/138] from @krepe90

## Version 1.8.0
- Incorporate changes for App Store Server API v1.15 and App Store Server Notifications v2.15 [https://github.com/apple/app-store-server-library-python/pull/134]

## Version 1.7.0
- Update the SignedDataVerifier to cache verified certificate chains, improving performance [https://github.com/apple/app-store-server-library-python/pull/122]

## Version 1.6.0
- Update README to improve Dependabot link discovery [https://github.com/apple/app-store-server-library-python/pull/119]

## Version 1.5.0
- Add an async client built on httpx [https://github.com/apple/app-store-server-library-python/pull/105]
- Drop Python 3.7 support [https://github.com/apple/app-store-server-library-python/pull/106]
- Add check for original transaction id in legacy receipts [https://github.com/apple/app-store-server-library-python/pull/104] from @willhnation

## Version 1.4.0
- Incorporate changes for App Store Server API v1.13 and App Store Server Notifications v2.13 [https://github.com/apple/app-store-server-library-python/pull/102]
- Remove the upper limit on libraries that are unlikely to break upon upgrade [https://github.com/apple/app-store-server-library-python/pull/101]

## Version 1.3.0
- Incorporate changes for App Store Server API v1.12 and App Store Server Notifications v2.12 [https://github.com/apple/app-store-server-library-python/pull/95]
- Fix deprecation warnings from cryptography [https://github.com/apple/app-store-server-library-python/pull/94] from @WFT
- Replace use of deprecated datetime.utcnow() [https://github.com/apple/app-store-server-library-python/pull/93] from @WFT
- Cache cattrs values to prevent memory leak [https://github.com/apple/app-store-server-library-python/pull/92] from @Reskov

## Version 1.2.1
- Fix issue with OfferType in JWSTransactionDecodedPayload [https://github.com/apple/app-store-server-library-python/pull/88] from @devinwang

## Version 1.2.0
- Incorporate changes for App Store Server API v1.11 and App Store Server Notifications v2.11 [https://github.com/apple/app-store-server-library-python/pull/85]
- Various documentation and quality of life improvements, including contributions from @CallumWatkins, @hakusai22, and @sunny-dubey

## Version 1.1.0
- Support App Store Server Notifications v2.10 [https://github.com/apple/app-store-server-library-python/pull/65]
- Bump cryptography and pyOpenSSL maximum versions [https://github.com/apple/app-store-server-library-python/pull/61]/[https://github.com/apple/app-store-server-library-python/pull/63]
- Require appAppleId in SignedDataVerifier for the Production environment [https://github.com/apple/app-store-server-library-python/pull/60]

## 1.0.0
- Add error message to APIException [https://github.com/apple/app-store-server-library-python/pull/52]

## 0.3.0
- Add missing status field to the Data model [https://github.com/apple/app-store-server-library-python/pull/33]
- Add error codes from App Store Server API v1.9 [https://github.com/apple/app-store-server-library-python/pull/39]
- Add new fields from App Store Server API v1.10 [https://github.com/apple/app-store-server-library-python/pull/46]
- Add support for reading unknown enum values [https://github.com/apple/app-store-server-library-python/pull/45]
- Add support for Xcode and LocalTesting environments [https://github.com/apple/app-store-server-library-python/pull/44]

## 0.2.1
- Add py.typed file [https://github.com/apple/app-store-server-library-python/pull/19]
- Correct type annotation in PromotionalOfferSignatureCreator [https://github.com/apple/app-store-server-library-python/pull/17]

## 0.2.0

- Correct type in LastTransactionsItem's status field [https://github.com/apple/app-store-server-library-python/pull/11]
- Fix default value None for fields should require an Optional type [https://github.com/apple/app-store-server-library-python/pull/6]
