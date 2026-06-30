# [API] POST /offerwall/adm/settlements/download

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Offerwall Adm Settlements Download |
| Method | `POST` |
| Path | `/offerwall/adm/settlements/download` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/offerwall|domain: offerwall]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/offerwall|domain: offerwall]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST asyncV2Api.downloadExcel`
- API client file: `tagby-admin-front/src/views/offerwall/monthly/composables/useOfferwallMonthlyApi.js`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-admin-front/src/views/offerwall/monthly/composables/useOfferwallMonthlyApi.js#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/offerwall/monthly/composables/useOfferwallMonthlyApi.js [route-audit: live_direct via offerwall-monthly]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /offerwall/adm/settlements/download`
  - Handler: `download_offerwall_settlements`
  - Source: `tagby-backend/application/api/src/endpoint/offerwall/adm.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/offerwall/monthly/composables/useOfferwallMonthlyApi.js [route-audit: live_direct via offerwall-monthly]`

### App logic impact
- `tagby-admin-front/src/views/offerwall/monthly/composables/useOfferwallMonthlyApi.js#downloadExcel`

### Backend impact
- `tagby-backend/application/api/src/endpoint/offerwall/adm.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /campaign-order/download`.
- App flow appears migrated or aliased: `POST /manage/order-re/download-excel`.
- App flow appears migrated or aliased: `GET /manage/receipt/excel`.
- App flow appears migrated or aliased: `GET /posting-confirm/estimate/download`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST campaign-order download|POST /campaign-order/download]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST manage order-re download-excel|POST /manage/order-re/download-excel]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage receipt excel|GET /manage/receipt/excel]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET posting-confirm estimate download|GET /posting-confirm/estimate/download]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST campaign-order download|POST /campaign-order/download]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage order-re download-excel|POST /manage/order-re/download-excel]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage receipt excel|GET /manage/receipt/excel]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET point exchange excel adm|GET /point/exchange/excel/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET posting-confirm estimate download|GET /posting-confirm/estimate/download]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
