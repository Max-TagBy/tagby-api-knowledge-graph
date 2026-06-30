# [API] POST /instagram-dm/target/bulk-create/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Instagram Dm Target Bulk Create Adm |
| Method | `POST` |
| Path | `/instagram-dm/target/bulk-create/adm` |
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
- API client: `POST asyncV2Api.addTargetList`
- API client file: `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js`
- Repository method(s): `addTargetList`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#addTargetList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /instagram-dm/target/bulk-create/adm`
  - Handler: `add_dm_targets`
  - Source: `tagby-backend/application/api/src/endpoint/instagram_dm/target.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`

### App logic impact
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#addTargetList`

### Backend impact
- `tagby-backend/application/api/src/endpoint/instagram_dm/target.py`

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
