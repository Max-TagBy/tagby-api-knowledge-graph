# [API] POST /auth/email/forgot-password/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Email Forgot Password Biz |
| Method | `POST` |
| Path | `/auth/email/forgot-password/biz` |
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
- API client: `POST fastApi.useFindPassword`
- API client file: `tagby-frontend/apps/main/composables/auth/useFindPassword.ts`
- Repository method(s): `useFindPassword`
- Repository caller(s):
  - `tagby-frontend/apps/main/composables/auth/useFindPassword.ts#useFindPassword`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/composables/auth/useFindPassword.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.resendFindPasswordEmail`
- API client file: `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Repository method(s): `resendFindPasswordEmail`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#resendFindPasswordEmail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/email/forgot-password/biz`
  - Handler: `adv_forgot_password`
  - Source: `tagby-backend/application/api/src/endpoint/auth/email.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/composables/auth/useFindPassword.ts`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`

### App logic impact
- `tagby-frontend/apps/main/composables/auth/useFindPassword.ts#useFindPassword`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#resendFindPasswordEmail`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/email.py`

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
