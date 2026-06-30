# [API] POST /influencer/auth/sms

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Auth Sms |
| Method | `POST` |
| Path | `/influencer/auth/sms` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST this.httpClient.logout`
- API client file: `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Repository method(s): `logout`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts#logout`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/auth/influencer.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /influencer/auth/sms`
  - Handler: `InfluencerInfoViewSet.auth_sms`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/link/apis/auth/influencer.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/auth/influencer.ts#logout`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /auth/logout/biz`.
- App flow appears migrated or aliased: `GET /influencer/logout`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST auth logout biz|POST /auth/logout/biz]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET influencer logout|GET /influencer/logout]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET auth logout|GET /auth/logout]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST auth logout biz|POST /auth/logout/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST biz business|POST /biz/business]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST influencer join finish|POST /influencer/join/finish]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET influencer logout|GET /influencer/logout]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
