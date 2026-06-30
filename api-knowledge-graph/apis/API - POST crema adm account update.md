# [API] POST /crema/adm/account/update

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Crema Adm Account Update |
| Method | `POST` |
| Path | `/crema/adm/account/update` |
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
- [[domains/crema|domain: crema]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/crema|domain: crema]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST asyncV2Api.updateCremaAccount`
- API client file: `tagby-admin-front/src/views/member/crema/detail/composables/useCremaDetailApi.js`
- Repository method(s): `updateCremaAccount`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/crema/detail/composables/useCremaDetailApi.js#updateCremaAccount`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/crema/detail/composables/useCremaDetailApi.js [route-audit: live_depth via member-crema-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /crema/adm/account/update`
  - Handler: `update_crema_account`
  - Source: `tagby-backend/application/api/src/endpoint/crema/adm.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/crema/detail/composables/useCremaDetailApi.js [route-audit: live_depth via member-crema-detail]`

### App logic impact
- `tagby-admin-front/src/views/member/crema/detail/composables/useCremaDetailApi.js#updateCremaAccount`

### Backend impact
- `tagby-backend/application/api/src/endpoint/crema/adm.py`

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
