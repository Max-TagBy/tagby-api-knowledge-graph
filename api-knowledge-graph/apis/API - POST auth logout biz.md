# [API] POST /auth/logout/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Logout Biz |
| Method | `POST` |
| Path | `/auth/logout/biz` |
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
- API client: `POST fastApi.logout`
- API client file: `tagby-frontend/apps/tagby/src/store/hooks/useUserAccount.ts`
- Repository method(s): `logout`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/store/hooks/useUserAccount.ts#logout`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/store/hooks/useUserAccount.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/logout/biz`
  - Handler: `logout`
  - Source: `tagby-backend/application/api/src/endpoint/auth/logout.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/store/hooks/useUserAccount.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/store/hooks/useUserAccount.ts#logout`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/logout.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /auth/logout`.
- App flow appears migrated or aliased: `POST /biz/business`.
- App flow appears migrated or aliased: `POST /influencer/auth/sms`.
- App flow appears migrated or aliased: `POST /influencer/join/finish`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET auth logout|GET /auth/logout]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST biz business|POST /biz/business]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST influencer auth sms|POST /influencer/auth/sms]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST influencer join finish|POST /influencer/join/finish]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET auth logout|GET /auth/logout]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST biz business|POST /biz/business]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST influencer auth sms|POST /influencer/auth/sms]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST influencer join finish|POST /influencer/join/finish]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET influencer logout|GET /influencer/logout]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
