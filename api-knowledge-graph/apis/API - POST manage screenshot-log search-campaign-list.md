# [API] POST /manage/screenshot-log/search-campaign-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Screenshot Log Search Campaign List |
| Method | `POST` |
| Path | `/manage/screenshot-log/search-campaign-list` |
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
- API client: `POST axiosFrame.searchCampaignList`
- API client file: `tagby-admin-front/src/views/campaign/screenshot-log/list/api.js`
- Repository method(s): `searchCampaignList`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/screenshot-log/list/api.js#searchCampaignList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/screenshot-log/list/api.js [route-audit: live_direct via screenshot-log-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/screenshot-log/search-campaign-list`
  - Handler: `ScreenshotLogAdminViewSet.search_campaign_list`
  - Source: `tagby-api-2.0/tagby_api/views/admin/screenshot_log.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/campaign/screenshot-log/list/api.js [route-audit: live_direct via screenshot-log-list]`

### App logic impact
- `tagby-admin-front/src/views/campaign/screenshot-log/list/api.js#searchCampaignList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/screenshot_log.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage app-widget search-campaign-list|POST /manage/app-widget/search-campaign-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
