# [API] POST /share/set/biz/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Share Set Biz |
| Method | `POST` |
| Path | `/share/set/biz/` |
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
- [[domains/share|domain: share]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/share|domain: share]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.post`
- API client file: `tagby-frontend/apps/tagby/src/api/share/link/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/share/link/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/share/link/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.initShareLinkData`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Select/ShareLinkModal.vue`
- Repository method(s): `initShareLinkData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Select/ShareLinkModal.vue#initShareLinkData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Select/ShareLinkModal.vue`
- Usage status: `used`

### tagby-frontend
- API client: `POST axios.post`
- API client file: `tagby-frontend/apps/tagby/src/components/influencer/Hooks/createInfluencerShareLink.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/influencer/Hooks/createInfluencerShareLink.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/influencer/Hooks/createInfluencerShareLink.ts`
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
- `tagby-frontend/apps/tagby/src/api/share/link/index.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Select/ShareLinkModal.vue`
- `tagby-frontend/apps/tagby/src/components/influencer/Hooks/createInfluencerShareLink.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/share/link/index.ts`
- `tagby-frontend/apps/tagby/src/components/Campaign/Manage/Components/Select/ShareLinkModal.vue#initShareLinkData`
- `tagby-frontend/apps/tagby/src/components/influencer/Hooks/createInfluencerShareLink.ts`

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
