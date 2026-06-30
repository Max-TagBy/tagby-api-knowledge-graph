# [API] POST /delivery/update-tracking-info

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Update Tracking Info |
| Method | `POST` |
| Path | `/delivery/update-tracking-info` |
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
- [[domains/delivery|domain: delivery]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/delivery|domain: delivery]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.getOrderDetail`
- API client file: `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts`
- Repository method(s): `getOrderDetail`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts#getOrderDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST,PUT /delivery/update-tracking-info`
  - Handler: `DeliveryInfoViewset.update_tracking_info`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/delivery.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts#getOrderDetail`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/delivery.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage order <int idx>|GET /manage/order/<int:idx>/]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST order download vendor|POST /order/download/vendor/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET v2 order detail vendor|GET /v2/order/detail/vendor]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
