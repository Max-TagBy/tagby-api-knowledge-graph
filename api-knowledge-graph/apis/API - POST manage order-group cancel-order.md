# [API] POST /manage/order-group/cancel-order

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Order Group Cancel Order |
| Method | `POST` |
| Path | `/manage/order-group/cancel-order` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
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
- API client: `POST axiosFrame.cancelOrder`
- API client file: `tagby-admin-front/src/views/commerce/order-group/detail/api.js`
- Repository method(s): `cancelOrder`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/order-group/detail/api.js#cancelOrder`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/order-group/detail/api.js [route-audit: live_depth via commerce-order-group-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/order-group/cancel-order`
  - Handler: `OrderGroupAdminViewSet.cancel_order`
  - Source: `tagby-api-2.0/tagby_api/views/admin/order_group.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/order-group/detail/api.js [route-audit: live_depth via commerce-order-group-detail]`

### App logic impact
- `tagby-admin-front/src/views/commerce/order-group/detail/api.js#cancelOrder`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/order_group.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage expg-re cancel-order|POST /manage/expg-re/cancel-order]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage order cancel|POST /manage/order/cancel]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
