# [API] POST /oauth/token

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Oauth Token |
| Method | `POST` |
| Path | `/oauth/token` |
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
- [[domains/oauth|domain: oauth]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/oauth|domain: oauth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST this.httpClient.constructor`
- API client file: `tagby-frontend/apps/link/apis/auth/sdks/kakao.ts`
- Repository method(s): `constructor`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/sdks/kakao.ts#constructor`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/sdks/kakao.ts`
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
- `tagby-frontend/apps/link/apis/auth/sdks/kakao.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/auth/sdks/kakao.ts#constructor`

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
| `same-app-flow` | [[apis/API - GET crema account|GET /crema/account]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST crema account register|POST /crema/account/register]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT crema account update|PUT /crema/account/update]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET intoss applied-campaigns|GET /intoss/applied-campaigns]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST intoss apply-campaign|POST /intoss/apply-campaign]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report inf|GET /report/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-insta-and-get-insights inf|POST /report/sns-entry/auth-insta-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-tiktok-and-get-insights inf|POST /report/sns-entry/auth-tiktok-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-youtube-and-get-insights inf|POST /report/sns-entry/auth-youtube-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report validate-input inf|POST /report/validate-input/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET top-banner biz|GET /top-banner/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
