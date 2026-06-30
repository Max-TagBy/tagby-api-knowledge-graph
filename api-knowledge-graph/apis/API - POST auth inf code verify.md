# [API] POST /auth/inf/code/verify

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Inf Code Verify |
| Method | `POST` |
| Path | `/auth/inf/code/verify` |
| Current state | `active-backend` |
| Used by | `tagby-app-2.0` |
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
- [[domains/auth|domain: auth]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST SignUpAsyncApi.verifyCode`
- API client file: `tagby-app-2.0/lib/data/network/api/sign_up_async_api.dart`
- Repository method(s): `verifyCode`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#verifyCode`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/input_code_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/launch/sign_up/screen/input_code_screen.dart#InputCodeScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/inf/code/verify`
  - Handler: `verify_code_for_influencer`
  - Source: `tagby-backend/application/api/src/endpoint/auth/inf.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/launch/sign_up/screen/input_code_screen.dart#InputCodeScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/sign_up_repository.dart#verifyCode`
- `tagby-app-2.0/lib/features/launch/sign_up/screen/input_code_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/inf.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /influencer/code/verify`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST influencer code verify|POST /influencer/code/verify]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST influencer code verify|POST /influencer/code/verify]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
