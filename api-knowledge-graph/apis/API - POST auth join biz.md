# [API] POST /auth/join/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Join Biz |
| Method | `POST` |
| Path | `/auth/join/biz` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-async-2.0, tagby-backend` |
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
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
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
- Route: `POST /auth/join/biz`
  - Handler: `adv_join`
  - Source: `tagby-backend/application/api/src/endpoint/auth/join.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /auth/join/biz`
  - Handler: `adv_login`
  - Source: `tagby-async-2.0/src/endpoint/auth/join.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/components/sign/useSignup.ts`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts`

### App logic impact
- `tagby-frontend/apps/main/components/sign/useSignup.ts#sendGAEvent`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useSignup.ts#sendGAEvent`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/join.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/auth/join.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST auth email resend biz|POST /auth/email/resend/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
