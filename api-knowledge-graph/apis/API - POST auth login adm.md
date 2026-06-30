# [API] POST /auth/login/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Login Adm |
| Method | `POST` |
| Path | `/auth/login/adm` |
| Current state | `active-provider` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0, tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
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
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `POST axios.login`
- API client file: `tagby-admin-front/src/auth/token/authService.js`
- Repository method(s): `login`
- Repository caller(s):
  - `tagby-admin-front/src/auth/token/authService.js#login`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.login`
- API client file: `tagby-admin-front/src/store/auth/index.js`
- Repository method(s): `login`
- Repository caller(s):
  - `tagby-admin-front/src/store/auth/index.js#login`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/login/adm`
  - Handler: `adm_login`
  - Source: `tagby-backend/application/api/src/endpoint/auth/login.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `POST /auth/login/adm`
  - Handler: `AuthViewSet.login_adm`
  - Source: `tagby-api-2.0/tagby_api/views/auth.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `POST /auth/login/adm`
  - Handler: `adm_login`
  - Source: `tagby-async-2.0/src/endpoint/auth/login.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-admin-front/src/auth/token/authService.js#login`
- `tagby-admin-front/src/store/auth/index.js#login`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/login.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/auth.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/auth/login.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
- App flow appears migrated or aliased: `POST /auth/login/vendor`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST auth login vendor|POST /auth/login/vendor]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST api v3 facebook get_branded_token|POST /api/v3/facebook/get_branded_token]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login inf|POST /auth/login/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login vendor|POST /auth/login/vendor]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST login|POST /login]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
