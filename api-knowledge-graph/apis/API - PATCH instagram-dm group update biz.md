# [API] PATCH /instagram-dm/group/update/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Instagram Dm Group Update Biz |
| Method | `PATCH` |
| Path | `/instagram-dm/group/update/biz` |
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
- [[domains/instagram-dm|domain: instagram-dm]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/instagram-dm|domain: instagram-dm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PATCH fastApi.useInstagramDmGroupUpdateMutation`
- API client file: `tagby-frontend/apps/tagby/src/components/Hooks/queries/instagram-dm/group.ts`
- Repository method(s): `useInstagramDmGroupUpdateMutation`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/instagram-dm/group.ts#useInstagramDmGroupUpdateMutation`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/queries/instagram-dm/group.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PATCH /instagram-dm/group/update/biz`
  - Handler: `update_adv_dm_group`
  - Source: `tagby-backend/application/api/src/endpoint/instagram_dm/group.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/instagram-dm/group.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Hooks/queries/instagram-dm/group.ts#useInstagramDmGroupUpdateMutation`

### Backend impact
- `tagby-backend/application/api/src/endpoint/instagram_dm/group.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
