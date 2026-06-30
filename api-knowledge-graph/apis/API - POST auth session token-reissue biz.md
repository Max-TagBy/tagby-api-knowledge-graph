# [API] POST /auth/session/token-reissue/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Session Token Reissue Biz |
| Method | `POST` |
| Path | `/auth/session/token-reissue/biz` |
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
- [[domains/auth|domain: auth]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST fastApi.requestReLogin`
- API client file: `tagby-frontend/apps/main/plugins/ofetch.ts`
- Repository method(s): `requestReLogin`
- Repository caller(s):
  - `tagby-frontend/apps/main/plugins/ofetch.ts#requestReLogin`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/plugins/ofetch.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.isTokenExpired`
- API client file: `tagby-frontend/apps/tagby/src/libs/auth.ts`
- Repository method(s): `isTokenExpired`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/libs/auth.ts#isTokenExpired`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/libs/auth.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/session/token-reissue/biz`
  - Handler: `token_reissue`
  - Source: `tagby-backend/application/api/src/endpoint/auth/session.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/plugins/ofetch.ts`
- `tagby-frontend/apps/tagby/src/libs/auth.ts`

### App logic impact
- `tagby-frontend/apps/main/plugins/ofetch.ts#requestReLogin`
- `tagby-frontend/apps/tagby/src/libs/auth.ts#isTokenExpired`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/session.py`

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
