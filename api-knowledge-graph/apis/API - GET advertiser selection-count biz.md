# [API] GET /advertiser/selection-count/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Advertiser Selection Count Biz |
| Method | `GET` |
| Path | `/advertiser/selection-count/biz` |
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
- [[domains/advertiser|domain: advertiser]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/advertiser|domain: advertiser]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET authFastApi.useSelectCampaignParticipantPermission`
- API client file: `tagby-frontend/apps/tagby/src/components/Hooks/permission/useCampaignPermission.ts`
- Repository method(s): `useSelectCampaignParticipantPermission`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/permission/useCampaignPermission.ts#useSelectCampaignParticipantPermission`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Hooks/permission/useCampaignPermission.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /advertiser/selection-count/biz`
  - Handler: `get_selection_count`
  - Source: `tagby-backend/application/api/src/endpoint/user/advertiser/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Hooks/permission/useCampaignPermission.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Hooks/permission/useCampaignPermission.ts#useSelectCampaignParticipantPermission`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/advertiser/__init__.py`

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
