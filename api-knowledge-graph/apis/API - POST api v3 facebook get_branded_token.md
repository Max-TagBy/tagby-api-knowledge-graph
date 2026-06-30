# [API] POST /api/v3/facebook/get_branded_token

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Api V3 Facebook Get Branded Token |
| Method | `POST` |
| Path | `/api/v3/facebook/get_branded_token` |
| Current state | `used` |
| Used by | `tagby-frontend` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/api|domain: api]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/api|domain: api]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.login`
- API client file: `tagby-frontend/apps/tagby/src/api/sns-module/index.ts`
- Repository method(s): `login`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/sns-module/index.ts#login`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/sns-module/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/sns-module/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/sns-module/index.ts#login`

### Backend impact
- not discovered

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- No migration or alias signal discovered.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST auth login adm|POST /auth/login/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login inf|POST /auth/login/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth login vendor|POST /auth/login/vendor]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST login|POST /login]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
