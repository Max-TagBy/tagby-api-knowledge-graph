# [API] GET /manage/advertiser/timelines

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Advertiser Timelines |
| Method | `GET` |
| Path | `/manage/advertiser/timelines` |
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
- API client: `GET axios.fetchAdvTimeline`
- API client file: `tagby-admin-front/src/views/member/userStoreModule.js`
- Repository method(s): `fetchAdvTimeline`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/userStoreModule.js#fetchAdvTimeline`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/userStoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchTimelines`
- API client file: `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js`
- Repository method(s): `fetchTimelines`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#fetchTimelines`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchAdvTimeline`
- API client file: `tagby-admin-front/src/views/member/advertiser/list/storeModule.js`
- Repository method(s): `fetchAdvTimeline`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/advertiser/list/storeModule.js#fetchAdvTimeline`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/advertiser/list/storeModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchTimelines`
- API client file: `tagby-admin-front/src/store/tagby/advertiser.js`
- Repository method(s): `fetchTimelines`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/advertiser.js#fetchTimelines`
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
- Route: `GET /manage/advertiser/timelines`
  - Handler: `AdvertiserAdminViewSet.get_timelines`
  - Source: `tagby-api-2.0/tagby_api/views/admin/advertiser.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`
- `tagby-admin-front/src/views/member/advertiser/list/storeModule.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/member/userStoreModule.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/store/tagby/advertiser.js#fetchTimelines`
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#fetchTimelines`
- `tagby-admin-front/src/views/member/advertiser/list/storeModule.js#fetchAdvTimeline`
- `tagby-admin-front/src/views/member/userStoreModule.js#fetchAdvTimeline`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/advertiser.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage app-widget timelines|GET /manage/app-widget/timelines]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget {idx} timelines|GET /manage/app-widget/{idx}/timelines/]] | Same app repository method |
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
