# [API] POST /manage/banner/{idx}/update/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Banner {Idx} Update |
| Method | `POST` |
| Path | `/manage/banner/{idx}/update/` |
| Current state | `used` |
| Used by | `tagby-admin-front` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/manage|domain: manage]]
- [[repos/tagby-admin-front|tagby-admin-front]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/manage|domain: manage]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST axios.update`
- API client file: `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js`
- Repository method(s): `update`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js#update`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js [route-audit: live_depth via app-widget-banner-detail]`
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
- `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js [route-audit: live_depth via app-widget-banner-detail]`

### App logic impact
- `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js#update`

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
| `same-app-flow` | [[apis/API - POST manage app-widget {pk} update|POST /manage/app-widget/{pk}/update]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
