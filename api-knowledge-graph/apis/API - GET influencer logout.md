# [API] GET /influencer/logout

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Logout |
| Method | `GET` |
| Path | `/influencer/logout` |
| Current state | `active-mixed` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0, tagby-backend` |
| Provider status | `both` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET this.httpClient.logout`
- API client file: `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Repository method(s): `logout`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts#logout`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Usage status: `used`

### tagby-frontend
- API client: `GET tagbyAPI.logout`
- API client file: `tagby-frontend/apps/link/apis/auth/login.ts`
- Repository method(s): `logout`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/login.ts#logout`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/login.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /influencer/logout`
  - Handler: `logout`
  - Source: `tagby-backend/application/api/src/endpoint/user/influencer/logout.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `GET /influencer/logout`
  - Handler: `InfluencerInfoViewSet.logout`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-mixed`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/link/apis/auth/influencer.ts`
- `tagby-frontend/apps/link/apis/auth/login.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/auth/influencer.ts#logout`
- `tagby-frontend/apps/link/apis/auth/login.ts#logout`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/influencer/logout.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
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
| `same-app-flow` | [[apis/API - POST auth logout biz|POST /auth/logout/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST biz business|POST /biz/business]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST influencer auth sms|POST /influencer/auth/sms]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST influencer join finish|POST /influencer/join/finish]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
