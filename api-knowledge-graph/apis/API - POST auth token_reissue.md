# [API] POST /auth/token_reissue

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Token Reissue |
| Method | `POST` |
| Path | `/auth/token_reissue` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front, tagby-app-2.0` |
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
- [[domains/auth|domain: auth]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST AuthApi.refreshToken`
- API client file: `tagby-app-2.0/lib/data/network/api/auth_api.dart`
- Repository method(s): `not discovered`
- Repository caller(s):
  - not discovered
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `declared-only`

### tagby-admin-front
- API client: `POST axios.reIssueAccessToken`
- API client file: `tagby-admin-front/src/auth/token/checkIsLogin.js`
- Repository method(s): `reIssueAccessToken`
- Repository caller(s):
  - `tagby-admin-front/src/auth/token/checkIsLogin.js#reIssueAccessToken`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.refreshTokenIfNeeded`
- API client file: `tagby-admin-front/src/auth/token/authService.js`
- Repository method(s): `refreshTokenIfNeeded`
- Repository caller(s):
  - `tagby-admin-front/src/auth/token/authService.js#refreshTokenIfNeeded`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.refreshTokenIfNeeded`
- API client file: `tagby-admin-front/src/libs/apiClient.js`
- Repository method(s): `refreshTokenIfNeeded`
- Repository caller(s):
  - `tagby-admin-front/src/libs/apiClient.js#refreshTokenIfNeeded`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.refreshAccessToken`
- API client file: `tagby-admin-front/src/store/auth/index.js`
- Repository method(s): `refreshAccessToken`
- Repository caller(s):
  - `tagby-admin-front/src/store/auth/index.js#refreshAccessToken`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /auth/token_reissue`
  - Handler: `AuthViewSet.token_reissue`
  - Source: `tagby-api-2.0/tagby_api/views/auth.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-admin-front/src/auth/token/authService.js#refreshTokenIfNeeded`
- `tagby-admin-front/src/auth/token/checkIsLogin.js#reIssueAccessToken`
- `tagby-admin-front/src/libs/apiClient.js#refreshTokenIfNeeded`
- `tagby-admin-front/src/store/auth/index.js#refreshAccessToken`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/auth.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
