# [API] GET /manage/dm-group/detail

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Dm Group Detail |
| Method | `GET` |
| Path | `/manage/dm-group/detail` |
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
- API client: `GET axiosFrame.getDetail`
- API client file: `tagby-admin-front/src/views/template/detail/v7/api.js`
- Repository method(s): `getDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v7/api.js#getDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v7/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getDetail`
- API client file: `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js`
- Repository method(s): `getDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js#getDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js [route-audit: url_only_candidate_dead via campaign-simple-recruit-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /manage/dm-group/detail`
  - Handler: `DmGroupAdminViewSet.get_detail`
  - Source: `tagby-api-2.0/tagby_api/views/admin/dm_group.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js [route-audit: url_only_candidate_dead via campaign-simple-recruit-detail]`
- `tagby-admin-front/src/views/template/detail/v7/api.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js#getDetail`
- `tagby-admin-front/src/views/template/detail/v7/api.js#getDetail`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/dm_group.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /commerce/myshop/product/member`.
- App flow appears migrated or aliased: `GET /commerce/product/detail/shp`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET commerce myshop product member|GET /commerce/myshop/product/member]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET commerce product detail shp|GET /commerce/product/detail/shp]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET commerce myshop product member|GET /commerce/myshop/product/member]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET commerce product detail shp|GET /commerce/product/detail/shp]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget-re detail|GET /manage/app-widget-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage expg-re detail|GET /manage/expg-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage inf-re detail|GET /manage/inf-re/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage order-group detail|GET /manage/order-group/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage screenshot-log detail|GET /manage/screenshot-log/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage update-content-re detail|GET /manage/update-content-re/detail]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
