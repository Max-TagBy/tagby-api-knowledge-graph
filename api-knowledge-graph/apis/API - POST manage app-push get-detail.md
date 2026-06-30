# [API] POST /manage/app-push/get-detail

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage App Push Get Detail |
| Method | `POST` |
| Path | `/manage/app-push/get-detail` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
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
- API client: `POST axiosFrame.getDetail`
- API client file: `tagby-admin-front/src/views/template/detail/v4/api.js`
- Repository method(s): `getDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v4/api.js#getDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v4/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.fetchDetail`
- API client file: `tagby-admin-front/src/views/template/detail/v3/storeModule.js`
- Repository method(s): `fetchDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v3/storeModule.js#fetchDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v3/storeModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.getDetail`
- API client file: `tagby-admin-front/src/views/message/app-push/detail/api.js`
- Repository method(s): `getDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/app-push/detail/api.js#getDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/app-push/detail/api.js [route-audit: live_depth via message-app-push-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/app-push/get-detail`
  - Handler: `AppPushAdminViewSet.get_detail`
  - Source: `tagby-api-2.0/tagby_api/views/admin/app_push.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/message/app-push/detail/api.js [route-audit: live_depth via message-app-push-create]`
- `tagby-admin-front/src/views/template/detail/v3/storeModule.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/template/detail/v4/api.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/message/app-push/detail/api.js#getDetail`
- `tagby-admin-front/src/views/template/detail/v3/storeModule.js#fetchDetail`
- `tagby-admin-front/src/views/template/detail/v4/api.js#getDetail`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/app_push.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /commerce/myshop/product/member`.
- App flow appears migrated or aliased: `GET /commerce/product/detail/shp`.
- App flow appears migrated or aliased: `GET /instagram-dm/group/detail/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET commerce myshop product member|GET /commerce/myshop/product/member]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET commerce product detail shp|GET /commerce/product/detail/shp]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET instagram-dm group detail adm|GET /instagram-dm/group/detail/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET commerce myshop product member|GET /commerce/myshop/product/member]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET commerce product detail shp|GET /commerce/product/detail/shp]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget-re detail|GET /manage/app-widget-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage dm-group detail|GET /manage/dm-group/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage expg-re detail|GET /manage/expg-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage inf-re detail|GET /manage/inf-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage order-group detail|GET /manage/order-group/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage screenshot-log detail|GET /manage/screenshot-log/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage update-content-re detail|GET /manage/update-content-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm group detail adm|GET /instagram-dm/group/detail/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget detail|GET /manage/app-widget/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget {pk}|GET /manage/app-widget/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage banner {idx}|GET /manage/banner/{idx}/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage brand-sns {pk}|GET /manage/brand-sns/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage notice-re notice-detail|GET /manage/notice-re/notice-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage posting-ranking-log get-detail|GET /manage/posting-ranking-log/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-update {pk}|GET /manage/product-update/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product {pk}|GET /manage/product/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
