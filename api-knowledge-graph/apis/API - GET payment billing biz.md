# [API] GET /payment/billing/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Payment Billing Biz |
| Method | `GET` |
| Path | `/payment/billing/biz` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/payment|domain: payment]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/payment|domain: payment]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET axios.getRegisteredCards`
- API client file: `tagby-frontend/apps/tagby/src/api/account/payment.ts`
- Repository method(s): `getRegisteredCards`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/account/payment.ts#getRegisteredCards`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/account/payment.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.fetchPayList`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`
- Repository method(s): `fetchPayList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts#fetchPayList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`
- Usage status: `used`

### tagby-frontend
- API client: `DELETE axios.deleteCard`
- API client file: `tagby-frontend/apps/tagby/src/views/MyPage.vue`
- Repository method(s): `deleteCard`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/MyPage.vue#deleteCard`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/MyPage.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.getCardList`
- API client file: `tagby-frontend/apps/tagby/src/views/MyPage.vue`
- Repository method(s): `getCardList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/MyPage.vue#getCardList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/MyPage.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET,POST,DELETE /payment/billing/biz`
  - Handler: `BillingInfoViewSet.billing_manage_adv`
  - Source: `tagby-api-2.0/tagby_api/views/payment/payment.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/account/payment.ts`
- `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`
- `tagby-frontend/apps/tagby/src/views/MyPage.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/account/payment.ts#getRegisteredCards`
- `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts#fetchPayList`
- `tagby-frontend/apps/tagby/src/views/MyPage.vue#deleteCard`
- `tagby-frontend/apps/tagby/src/views/MyPage.vue#getCardList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/payment/payment.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /pay/list/biz`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET pay list biz|GET /pay/list/biz]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET manage advertiser pay-list|GET /manage/advertiser/pay-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET pay list biz|GET /pay/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET payment pay fail biz|GET /payment/pay/fail/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
