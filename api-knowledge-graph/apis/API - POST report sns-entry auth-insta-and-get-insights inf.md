# [API] POST /report/sns-entry/auth-insta-and-get-insights/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Report Sns Entry Auth Insta And Get Insights Inf |
| Method | `POST` |
| Path | `/report/sns-entry/auth-insta-and-get-insights/inf` |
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
- [[domains/report|domain: report]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/report|domain: report]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST this.fastApi.constructor`
- API client file: `tagby-frontend/packages/api/src/endpoints/report/TagbyReportInfluencerFastApi.ts`
- Repository method(s): `constructor`
- Repository caller(s):
  - `tagby-frontend/packages/api/src/endpoints/report/TagbyReportInfluencerFastApi.ts#constructor`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/packages/api/src/endpoints/report/TagbyReportInfluencerFastApi.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /report/sns-entry/auth-insta-and-get-insights/inf`
  - Handler: `auth_instagram_and_get_insights`
  - Source: `tagby-backend/application/api/src/endpoint/report/inf.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /report/sns-entry/auth-insta-and-get-insights/inf`
  - Handler: `auth_instagram_and_get_insights`
  - Source: `tagby-async-2.0/src/endpoint/report/inf.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/packages/api/src/endpoints/report/TagbyReportInfluencerFastApi.ts`

### App logic impact
- `tagby-frontend/packages/api/src/endpoints/report/TagbyReportInfluencerFastApi.ts#constructor`

### Backend impact
- `tagby-backend/application/api/src/endpoint/report/inf.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/report/inf.py`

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
| `same-app-flow` | [[apis/API - GET intoss applied-campaigns|GET /intoss/applied-campaigns]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST intoss apply-campaign|POST /intoss/apply-campaign]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST oauth token|POST /oauth/token]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report inf|GET /report/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-tiktok-and-get-insights inf|POST /report/sns-entry/auth-tiktok-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report sns-entry auth-youtube-and-get-insights inf|POST /report/sns-entry/auth-youtube-and-get-insights/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report validate-input inf|POST /report/validate-input/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET top-banner biz|GET /top-banner/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
