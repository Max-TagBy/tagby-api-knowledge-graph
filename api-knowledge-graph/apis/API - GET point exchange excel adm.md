# [API] GET /point/exchange/excel/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Point Exchange Excel Adm |
| Method | `GET` |
| Path | `/point/exchange/excel/adm` |
| Current state | `active-provider` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/point|domain: point]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/point|domain: point]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET axios.excelExchange`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js`
- Repository method(s): `excelExchange`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#excelExchange`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET asyncV2Api.downloadExcel`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js [route-audit: live_direct via inf-adjust-exchange-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /point/exchange/excel/adm`
  - Handler: `get_inf_adjustment_point_exchange_excel_adm`
  - Source: `tagby-backend/application/api/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /point/exchange/excel/adm`
  - Handler: `get_inf_adjustment_point_exchange_excel_adm`
  - Source: `tagby-async-2.0/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js [route-audit: live_direct via inf-adjust-exchange-list]`
- `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#downloadExcel`
- `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#excelExchange`

### Backend impact
- `tagby-backend/application/api/src/endpoint/point/__init__.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/point/__init__.py`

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
| `same-app-flow` | [[apis/API - POST offerwall adm settlements download|POST /offerwall/adm/settlements/download]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET posting-confirm estimate download|GET /posting-confirm/estimate/download]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
