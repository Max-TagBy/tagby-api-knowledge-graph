# [API] POST /auth/login/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Login Inf |
| Method | `POST` |
| Path | `/auth/login/inf` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0, tagby-frontend` |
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
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST SignUpApi.loginWithSns`
- API client file: `tagby-app-2.0/lib/data/network/api/sign_up_api.dart`
- Repository method(s): `loginWithSns`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#loginWithSns`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-frontend
- API client: `POST this.httpClient.login`
- API client file: `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Repository method(s): `login`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts#login`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST tagbyAPI.tagbyAPI`
- API client file: `tagby-frontend/apps/link/apis/auth/login.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/login.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/login.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/login/inf`
  - Handler: `inf_login`
  - Source: `tagby-backend/application/api/src/endpoint/auth/login.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `POST /auth/login/inf`
  - Handler: `AuthViewSet.login_inf`
  - Source: `tagby-api-2.0/tagby_api/views/auth.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `POST /auth/login/inf`
  - Handler: `inf_login`
  - Source: `tagby-async-2.0/src/endpoint/auth/login.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart#CheckAccountScreen [route-audit: app_live_entrypoint]`
- `tagby-frontend/apps/link/apis/auth/influencer.ts`
- `tagby-frontend/apps/link/apis/auth/login.ts`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#loginWithSns`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/check_account_screen.dart`
- `tagby-frontend/apps/link/apis/auth/influencer.ts#login`
- `tagby-frontend/apps/link/apis/auth/login.ts`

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
| `same-app-flow` | [[apis/API - POST auth login adm|POST /auth/login/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login vendor|POST /auth/login/vendor]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST login|POST /login]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
