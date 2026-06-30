# [API] GET /campaign/v2/public-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign V2 Public List |
| Method | `GET` |
| Path | `/campaign/v2/public-list` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET tagbyAPI.get`
- API client file: `tagby-frontend/apps/intoss/src/api/campaign/list.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/list.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/list.ts`
- Usage status: `used`

### tagby-frontend
- API client: `GET tagbyAPI.tagbyAPI`
- API client file: `tagby-frontend/apps/link/apis/recruit/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/recruit/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/recruit/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `GET tagbyAPI.tagbyAPI`
- API client file: `tagby-frontend/apps/main/api/recruit/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/main/api/recruit/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/api/recruit/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /campaign/v2/public-list`
  - Handler: `CampaignViewSetV2.get_public_campaign_list`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/intoss/src/api/campaign/list.ts`
- `tagby-frontend/apps/link/apis/recruit/index.ts`
- `tagby-frontend/apps/main/api/recruit/index.ts`

### App logic impact
- `tagby-frontend/apps/intoss/src/api/campaign/list.ts`
- `tagby-frontend/apps/link/apis/recruit/index.ts`
- `tagby-frontend/apps/main/api/recruit/index.ts`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/new_campaign_register.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
