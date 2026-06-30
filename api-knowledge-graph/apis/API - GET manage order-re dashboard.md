# [API] GET /manage/order-re/dashboard

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Order Re Dashboard |
| Method | `GET` |
| Path | `/manage/order-re/dashboard` |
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
- API client: `GET axiosFrame.getDashboard`
- API client file: `tagby-admin-front/src/views/commerce/order/list/api.js`
- Repository method(s): `getDashboard`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/order/list/api.js#getDashboard`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/order/list/api.js [route-audit: live_direct via commerce-order-re-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getDashboard`
- API client file: `tagby-admin-front/src/views/test/list/api.js`
- Repository method(s): `getDashboard`
- Repository caller(s):
  - `tagby-admin-front/src/views/test/list/api.js#getDashboard`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/test/list/api.js [route-audit: url_only_candidate_dead via test-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getDashboard`
- API client file: `tagby-admin-front/src/views/template/list/v7/api.js`
- Repository method(s): `getDashboard`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/list/v7/api.js#getDashboard`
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
- Route: `GET /manage/order-re/dashboard`
  - Handler: `OrderReAdminViewSet.get_order_dashboard`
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
- `tagby-admin-front/src/views/commerce/order/list/api.js#getDashboard`
- `tagby-admin-front/src/views/template/list/v7/api.js#getDashboard`
- `tagby-admin-front/src/views/test/list/api.js#getDashboard`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/order_re.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET app-home-widget dashboard|GET /app-home-widget/dashboard]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
