# [API] POST /order/download/vendor/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Order Download Vendor |
| Method | `POST` |
| Path | `/order/download/vendor/` |
| Current state | `used` |
| Used by | `tagby-frontend` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/order|domain: order]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/order|domain: order]] | Endpoint first path segment |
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
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Order/OrderMethods.ts#getOrderDetail`

### Backend impact
- not discovered

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- No migration or alias signal discovered.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST delivery update-tracking-info|POST /delivery/update-tracking-info]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage order <int idx>|GET /manage/order/<int:idx>/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET v2 order detail vendor|GET /v2/order/detail/vendor]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
