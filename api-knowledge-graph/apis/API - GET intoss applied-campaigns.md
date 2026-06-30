# [API] GET /intoss/applied-campaigns

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Intoss Applied Campaigns |
| Method | `GET` |
| Path | `/intoss/applied-campaigns` |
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
- [[domains/intoss|domain: intoss]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/intoss|domain: intoss]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET asyncAPI.constructor`
- API client file: `tagby-frontend/apps/intoss/src/api/campaign/apply.ts`
- Repository method(s): `constructor`
- Repository caller(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/apply.ts#constructor`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/intoss/src/api/campaign/apply.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /intoss/applied-campaigns`
  - Handler: `get_applied_campaigns`
  - Source: `tagby-backend/application/api/src/endpoint/intoss.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/intoss/src/api/campaign/apply.ts`

### App logic impact
- `tagby-frontend/apps/intoss/src/api/campaign/apply.ts#constructor`

### Backend impact
- `tagby-backend/application/api/src/endpoint/intoss.py`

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
| `same-app-flow` | [[apis/API - GET crema account|GET /crema/account]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST crema account register|POST /crema/account/register]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT crema account update|PUT /crema/account/update]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST intoss apply-campaign|POST /intoss/apply-campaign]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST oauth token|POST /oauth/token]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report inf|GET /report/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-insta-and-get-insights inf|POST /report/sns-entry/auth-insta-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-tiktok-and-get-insights inf|POST /report/sns-entry/auth-tiktok-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-youtube-and-get-insights inf|POST /report/sns-entry/auth-youtube-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report validate-input inf|POST /report/validate-input/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET top-banner biz|GET /top-banner/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
