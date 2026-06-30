# [API] GET /payment/pay/fail/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Payment Pay Fail Biz |
| Method | `GET` |
| Path | `/payment/pay/fail/biz` |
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
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /payment/pay/fail/biz`
  - Handler: `PayInfoViewSet.get_fail_payment_adv`
  - Source: `tagby-api-2.0/tagby_api/views/payment/payment.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/account/payment.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/account/payment.ts#getRegisteredCards`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/payment/payment.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET payment billing biz|GET /payment/billing/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
