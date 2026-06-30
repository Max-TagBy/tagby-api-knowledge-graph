# [API] GET /commerce/myshop/product/member

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Myshop Product Member |
| Method | `GET` |
| Path | `/commerce/myshop/product/member` |
| Current state | `active-backend` |
| Used by | `tagby-commerce-2.0` |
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
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `GET fastAxios.getDetail`
- API client file: `tagby-commerce-2.0/src/api/product/index.ts`
- Repository method(s): `getDetail`
- Repository caller(s):
  - `tagby-commerce-2.0/src/api/product/index.ts#getDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/api/product/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/myshop/product/member`
  - Handler: `get_myshop_display_list_by_shopper`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/myshop.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/api/product/index.ts`

### App logic impact
- `tagby-commerce-2.0/src/api/product/index.ts#getDetail`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/myshop.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /manage/app-push/get-detail`.
- App flow appears migrated or aliased: `GET /manage/app-widget-re/detail`.
- App flow appears migrated or aliased: `GET /manage/dm-group/detail`.
- App flow appears migrated or aliased: `GET /manage/expg-re/detail`.
- App flow appears migrated or aliased: `GET /manage/inf-re/detail`.
- App flow appears migrated or aliased: `GET /manage/order-group/detail`.
- App flow appears migrated or aliased: `GET /manage/screenshot-log/detail`.
- App flow appears migrated or aliased: `GET /manage/update-content-re/detail`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage app-widget-re detail|GET /manage/app-widget-re/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage dm-group detail|GET /manage/dm-group/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage expg-re detail|GET /manage/expg-re/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage inf-re detail|GET /manage/inf-re/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage order-group detail|GET /manage/order-group/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage screenshot-log detail|GET /manage/screenshot-log/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage update-content-re detail|GET /manage/update-content-re/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET commerce product detail shp|GET /commerce/product/detail/shp]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget-re detail|GET /manage/app-widget-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage dm-group detail|GET /manage/dm-group/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage expg-re detail|GET /manage/expg-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage inf-re detail|GET /manage/inf-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage order-group detail|GET /manage/order-group/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage screenshot-log detail|GET /manage/screenshot-log/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage update-content-re detail|GET /manage/update-content-re/detail]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
