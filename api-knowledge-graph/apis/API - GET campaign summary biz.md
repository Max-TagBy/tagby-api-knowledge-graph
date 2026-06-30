# [API] GET /campaign/summary/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Summary Biz |
| Method | `GET` |
| Path | `/campaign/summary/biz` |
| Current state | `active-backend` |
| Used by | `tagby-frontend` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET authFastApi.getCampaignList`
- API client file: `tagby-frontend/apps/tagby/src/components/Dashboard/BasicDashboard.vue`
- Repository method(s): `getCampaignList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Dashboard/BasicDashboard.vue#getCampaignList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Dashboard/BasicDashboard.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/summary/biz`
  - Handler: `get_running_campaign_summary_biz`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/summary.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Dashboard/BasicDashboard.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Dashboard/BasicDashboard.vue#getCampaignList`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/summary.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /manage/inf-re/campaign-list`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET manage inf-re campaign-list|GET /manage/inf-re/campaign-list]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET manage inf-re campaign-list|GET /manage/inf-re/campaign-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
