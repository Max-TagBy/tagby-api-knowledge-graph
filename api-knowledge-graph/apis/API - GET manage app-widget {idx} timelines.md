# [API] GET /manage/app-widget/{idx}/timelines/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage App Widget {Idx} Timelines |
| Method | `GET` |
| Path | `/manage/app-widget/{idx}/timelines/` |
| Current state | `used` |
| Used by | `tagby-admin-front` |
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
- API client: `GET axios.fetchTimelines`
- API client file: `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js`
- Repository method(s): `fetchTimelines`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js#fetchTimelines`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js [route-audit: live_depth via app-widget-item-group-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchTimelines`
- API client file: `tagby-admin-front/src/store/tagby/appWidget.js`
- Repository method(s): `fetchTimelines`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/appWidget.js#fetchTimelines`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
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
- `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js [route-audit: live_depth via app-widget-item-group-detail]`

### App logic impact
- `tagby-admin-front/src/store/tagby/appWidget.js#fetchTimelines`
- `tagby-admin-front/src/views/app-widget/item-group/detail/storeModule.js#fetchTimelines`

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
| `same-app-flow` | [[apis/API - GET manage advertiser timelines|GET /manage/advertiser/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget timelines|GET /manage/app-widget/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage banner {idx} timelines|GET /manage/banner/{idx}/timelines/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage brand-sns {idx} timelines|GET /manage/brand-sns/{idx}/timelines/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage campaign compt timelines|GET /manage/campaign/compt/timelines/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage compt-re timelines|GET /manage/compt-re/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage hidden-compt {pk} timelines|GET /manage/hidden-compt/{pk}/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage influencer timelines|GET /manage/influencer/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage notice-re timelines|GET /manage/notice-re/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-update {pk} timelines|GET /manage/product-update/{pk}/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product {pk} timelines|GET /manage/product/{pk}/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage screenshot-job {pk} timelines|GET /manage/screenshot-job/{pk}/timelines]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
