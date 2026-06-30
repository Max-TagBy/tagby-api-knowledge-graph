# [API] POST /auth/login/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Login Biz |
| Method | `POST` |
| Path | `/auth/login/biz` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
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
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST fastApi.useLoginMutation`
- API client file: `tagby-frontend/apps/main/composables/auth/useLogin.ts`
- Repository method(s): `useLoginMutation`
- Repository caller(s):
  - `tagby-frontend/apps/main/composables/auth/useLogin.ts#useLoginMutation`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/composables/auth/useLogin.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastApi.useLoginMutation`
- API client file: `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useLogin.ts`
- Repository method(s): `useLoginMutation`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useLogin.ts#useLoginMutation`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useLogin.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/login/biz`
  - Handler: `adv_login`
  - Source: `tagby-backend/application/api/src/endpoint/auth/login.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `POST /auth/login/biz`
  - Handler: `AuthViewSet.login_adv`
  - Source: `tagby-api-2.0/tagby_api/views/auth.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `POST /auth/login/biz`
  - Handler: `adv_login`
  - Source: `tagby-async-2.0/src/endpoint/auth/login.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/composables/auth/useLogin.ts`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useLogin.ts`

### App logic impact
- `tagby-frontend/apps/main/composables/auth/useLogin.ts#useLoginMutation`
- `tagby-frontend/apps/tagby/src/components/Sign/Hooks/useLogin.ts#useLoginMutation`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/login.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/auth.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/auth/login.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
