# [API] GET /manage/banner/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Banner |
| Method | `GET` |
| Path | `/manage/banner/` |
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
- API client: `GET axios.fetchItems`
- API client file: `tagby-admin-front/src/views/app-widget/banner/list/storeModule.js`
- Repository method(s): `fetchItems`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/banner/list/storeModule.js#fetchItems`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/banner/list/storeModule.js [route-audit: live_depth via app-widget-banner-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.create`
- API client file: `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js`
- Repository method(s): `create`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js#create`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js [route-audit: live_depth via app-widget-banner-create]`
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
- `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js [route-audit: live_depth via app-widget-banner-create]`
- `tagby-admin-front/src/views/app-widget/banner/list/storeModule.js [route-audit: live_depth via app-widget-banner-list]`

### App logic impact
- `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js#create`
- `tagby-admin-front/src/views/app-widget/banner/list/storeModule.js#fetchItems`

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
| `same-app-flow` | [[apis/API - GET manage app-widget|GET /manage/app-widget/]] | Same app repository method |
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
| `same-app-flow` | [[apis/API - GET manage update-content|GET /manage/update-content/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
