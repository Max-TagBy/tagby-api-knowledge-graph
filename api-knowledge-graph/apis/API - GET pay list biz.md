# [API] GET /pay/list/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Pay List Biz |
| Method | `GET` |
| Path | `/pay/list/biz` |
| Current state | `active-backend` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/pay|domain: pay]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/pay|domain: pay]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.fetchPayList`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`
- Repository method(s): `fetchPayList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts#fetchPayList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /pay/list/biz`
  - Handler: `get_pay_list_biz`
  - Source: `tagby-backend/application/api/src/endpoint/pay.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/mypage/Payment/PaymentMethods.ts#fetchPayList`

### Backend impact
- `tagby-backend/application/api/src/endpoint/pay.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /manage/advertiser/pay-list`.
- App flow appears migrated or aliased: `GET /payment/billing/biz`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET manage advertiser pay-list|GET /manage/advertiser/pay-list]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET payment billing biz|GET /payment/billing/biz]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET manage advertiser pay-list|GET /manage/advertiser/pay-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET payment billing biz|GET /payment/billing/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
