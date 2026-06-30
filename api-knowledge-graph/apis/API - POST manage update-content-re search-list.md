# [API] POST /manage/update-content-re/search-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Update Content Re Search List |
| Method | `POST` |
| Path | `/manage/update-content-re/search-list` |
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
- API client: `POST axiosFrame.searchList`
- API client file: `tagby-admin-front/src/views/web-manage/update-content-re/list/api.js`
- Repository method(s): `searchList`
- Repository caller(s):
  - `tagby-admin-front/src/views/web-manage/update-content-re/list/api.js#searchList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/web-manage/update-content-re/list/api.js [route-audit: live_direct via update-content-re-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/update-content-re/search-list`
  - Handler: `UpdateContentReAdminViewSet.search_list`
  - Source: `tagby-api-2.0/tagby_api/views/admin/update_content_re.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/web-manage/update-content-re/list/api.js [route-audit: live_direct via update-content-re-list]`

### App logic impact
- `tagby-admin-front/src/views/web-manage/update-content-re/list/api.js#searchList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/update_content_re.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage app-widget-re search-list|POST /manage/app-widget-re/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage compt-re search-list|POST /manage/compt-re/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage expg-re search-list|POST /manage/expg-re/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage hidden-compt search-list|POST /manage/hidden-compt/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage inf-re search-list|POST /manage/inf-re/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage link-suggestion search-list|POST /manage/link-suggestion/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage order-re search-list|POST /manage/order-re/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage screenshot-log search-list|POST /manage/screenshot-log/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage sns search-list|POST /manage/sns/search-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
