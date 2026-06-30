# [API] POST /manage/order-re/download-excel

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Order Re Download Excel |
| Method | `POST` |
| Path | `/manage/order-re/download-excel` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/manage|domain: manage]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/manage|domain: manage]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST axiosFrame.downloadExcel`
- API client file: `tagby-admin-front/src/views/commerce/order/list/api.js`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/order/list/api.js#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/order/list/api.js [route-audit: live_direct via commerce-order-re-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.downloadExcel`
- API client file: `tagby-admin-front/src/views/test/list/api.js`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-admin-front/src/views/test/list/api.js#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/test/list/api.js [route-audit: url_only_candidate_dead via test-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.downloadExcel`
- API client file: `tagby-admin-front/src/views/template/list/v7/api.js`
- Repository method(s): `downloadExcel`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/list/v7/api.js#downloadExcel`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/list/v7/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/order-re/download-excel`
  - Handler: `OrderReAdminViewSet.download_excel`
  - Source: `tagby-api-2.0/tagby_api/views/admin/order_re.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/order/list/api.js [route-audit: live_direct via commerce-order-re-list]`
- `tagby-admin-front/src/views/template/list/v7/api.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/test/list/api.js [route-audit: url_only_candidate_dead via test-list]`

### App logic impact
- `tagby-admin-front/src/views/commerce/order/list/api.js#downloadExcel`
- `tagby-admin-front/src/views/template/list/v7/api.js#downloadExcel`
- `tagby-admin-front/src/views/test/list/api.js#downloadExcel`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/order_re.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /offerwall/adm/settlements/download`.
- App flow appears migrated or aliased: `GET /point/exchange/excel/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST offerwall adm settlements download|POST /offerwall/adm/settlements/download]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET point exchange excel adm|GET /point/exchange/excel/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST campaign-order download|POST /campaign-order/download]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage receipt excel|GET /manage/receipt/excel]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST offerwall adm settlements download|POST /offerwall/adm/settlements/download]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET point exchange excel adm|GET /point/exchange/excel/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET posting-confirm estimate download|GET /posting-confirm/estimate/download]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
