# [API] GET /async/link/landing/banner-open-condition/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Async Link Landing Banner Open Condition |
| Method | `GET` |
| Path | `/async/link/landing/banner-open-condition/` |
| Current state | `used` |
| Used by | `tagby-frontend` |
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
- [[domains/async|domain: async]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/async|domain: async]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET asyncAPI.getCurrentBannerCondition`
- API client file: `tagby-frontend/apps/link/apis/point/core.ts`
- Repository method(s): `getCurrentBannerCondition`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/point/core.ts#getCurrentBannerCondition`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/point/core.ts`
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
- `tagby-frontend/apps/link/apis/point/core.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/point/core.ts#getCurrentBannerCondition`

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
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
