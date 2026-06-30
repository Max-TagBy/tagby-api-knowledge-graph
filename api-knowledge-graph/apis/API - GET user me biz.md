# [API] GET /user/me/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | User Me Biz |
| Method | `GET` |
| Path | `/user/me/biz` |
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
- [[domains/user|domain: user]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/user|domain: user]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.getProfileData`
- API client file: `tagby-frontend/apps/tagby/src/api/account/account.ts`
- Repository method(s): `getProfileData`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/account/account.ts#getProfileData`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/account/account.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /user/me/biz`
  - Handler: `get_adv_me`
  - Source: `tagby-backend/application/api/src/endpoint/user/biz.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/account/account.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/account/account.ts#getProfileData`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/biz.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `PUT /biz/v2/me`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - PUT biz v2 me|PUT /biz/v2/me]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - PUT biz v2 me|PUT /biz/v2/me]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
