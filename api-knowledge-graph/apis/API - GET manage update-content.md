# [API] GET /manage/update-content/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Update Content |
| Method | `GET` |
| Path | `/manage/update-content/` |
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
- API client: `GET axios.fetchItems`
- API client file: `tagby-admin-front/src/views/update-content/list/storeModule.js`
- Repository method(s): `fetchItems`
- Repository caller(s):
  - `tagby-admin-front/src/views/update-content/list/storeModule.js#fetchItems`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/update-content/list/storeModule.js [route-audit: live_direct via update-content-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.create`
- API client file: `tagby-admin-front/src/views/update-content/create/storeModule.js`
- Repository method(s): `create`
- Repository caller(s):
  - `tagby-admin-front/src/views/update-content/create/storeModule.js#create`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/update-content/create/storeModule.js [route-audit: live_depth via update-content-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /manage/update-content/`
  - Handler: `UpdateContentadminViewSet.list`
  - Source: `tagby-api-2.0/tagby_api/views/admin/update_content.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/update-content/create/storeModule.js [route-audit: live_depth via update-content-create]`
- `tagby-admin-front/src/views/update-content/list/storeModule.js [route-audit: live_direct via update-content-list]`

### App logic impact
- `tagby-admin-front/src/views/update-content/create/storeModule.js#create`
- `tagby-admin-front/src/views/update-content/list/storeModule.js#fetchItems`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/update_content.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage app-widget|GET /manage/app-widget/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage banner|GET /manage/banner/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage brand-sns|GET /manage/brand-sns/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage compt-re items|GET /manage/compt-re/items]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage lead search-lead-list|POST /manage/lead/search-lead-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage notice-re search-notice-list|POST /manage/notice-re/search-notice-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage notification search-notification-list|POST /manage/notification/search-notification-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage pay list|GET /manage/pay/list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage point-point list|GET /manage/point-point/list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage posting-ranking-log|GET /manage/posting-ranking-log/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-update|GET /manage/product-update/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product|GET /manage/product/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage receipt|GET /manage/receipt/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage screenshot-job|GET /manage/screenshot-job/]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage sms-queue search-sms-queue-list|POST /manage/sms-queue/search-sms-queue-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage sms-result search-sms-result-list|POST /manage/sms-result/search-sms-result-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage store-adj search-list|POST /manage/store-adj/search-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage suggestion search-suggestion-list|POST /manage/suggestion/search-suggestion-list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage tracking-code|GET /manage/tracking-code/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
