# [API] POST /auth/email/resend/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Email Resend Biz |
| Method | `POST` |
| Path | `/auth/email/resend/biz` |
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
- API client: `POST fastApi.resend`
- API client file: `tagby-frontend/apps/main/components/sign/useSignup.ts`
- Repository method(s): `resend`
- Repository caller(s):
  - `tagby-frontend/apps/main/components/sign/useSignup.ts#resend`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/components/sign/useSignup.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.sendGAEvent`
- API client file: `tagby-frontend/apps/main/components/sign/useSignup.ts`
- Repository method(s): `sendGAEvent`
- Repository caller(s):
  - `tagby-frontend/apps/main/components/sign/useSignup.ts#sendGAEvent`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/components/sign/useSignup.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.resendJoinEmail`
- API client file: `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Repository method(s): `resendJoinEmail`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#resendJoinEmail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.sendGAEvent`
- API client file: `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Repository method(s): `sendGAEvent`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#sendGAEvent`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/email/resend/biz`
  - Handler: `adv_email_resend`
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
- `tagby-frontend/apps/main/components/sign/useSignup.ts`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`

### App logic impact
- `tagby-frontend/apps/main/components/sign/useSignup.ts#resend`
- `tagby-frontend/apps/main/components/sign/useSignup.ts#sendGAEvent`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#resendJoinEmail`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#sendGAEvent`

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
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST auth join biz|POST /auth/join/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
