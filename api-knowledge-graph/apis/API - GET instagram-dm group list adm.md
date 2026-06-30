# [API] GET /instagram-dm/group/list/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Instagram Dm Group List Adm |
| Method | `GET` |
| Path | `/instagram-dm/group/list/adm` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/instagram-dm|domain: instagram-dm]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/instagram-dm|domain: instagram-dm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET asyncV2Api.fetchDmGroupList`
- API client file: `tagby-admin-front/src/views/message/dm-group/list/composables/useDmGroupApi.js`
- Repository method(s): `fetchDmGroupList`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/dm-group/list/composables/useDmGroupApi.js#fetchDmGroupList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/dm-group/list/composables/useDmGroupApi.js [route-audit: live_direct via message-dm-group-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /instagram-dm/group/list/adm`
  - Handler: `search_dm_groups`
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
- `tagby-admin-front/src/views/message/dm-group/list/composables/useDmGroupApi.js [route-audit: live_direct via message-dm-group-list]`

### App logic impact
- `tagby-admin-front/src/views/message/dm-group/list/composables/useDmGroupApi.js#fetchDmGroupList`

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
