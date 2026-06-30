# [API] DELETE /link/schedule/inf/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Link Schedule Inf |
| Method | `DELETE` |
| Path | `/link/schedule/inf/` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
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
- [[domains/link|domain: link]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/link|domain: link]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `DELETE tagbyAPI.deleteSchedule`
- API client file: `tagby-frontend/apps/link/apis/schedule/core.ts`
- Repository method(s): `deleteSchedule`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts#deleteSchedule`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST tagbyAPI.getDisplayedSchedule`
- API client file: `tagby-frontend/apps/link/apis/schedule/core.ts`
- Repository method(s): `getDisplayedSchedule`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts#getDisplayedSchedule`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT tagbyAPI.getDisplayedSchedule`
- API client file: `tagby-frontend/apps/link/apis/schedule/core.ts`
- Repository method(s): `getDisplayedSchedule`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts#getDisplayedSchedule`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/schedule/core.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `ANY /link/schedule/inf/`
  - Handler: `link_schedule_manage`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/link/apis/schedule/core.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/schedule/core.ts#deleteSchedule`
- `tagby-frontend/apps/link/apis/schedule/core.ts#getDisplayedSchedule`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET async link schedule visitor|GET /async/link/schedule/visitor/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
