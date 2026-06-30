# [API] GET /campaign/suggest/possible-list/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Suggest Possible List Biz |
| Method | `GET` |
| Path | `/campaign/suggest/possible-list/biz` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET authFastApi.requestOffer`
- API client file: `tagby-frontend/apps/tagby/src/api/influencer/offer.ts`
- Repository method(s): `requestOffer`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/offer.ts#requestOffer`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/influencer/offer.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/suggest/possible-list/biz`
  - Handler: `get_possible_sns_list`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/suggest.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/influencer/offer.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/influencer/offer.ts#requestOffer`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/suggest.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /campaign-suggest/offer`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST campaign-suggest offer|POST /campaign-suggest/offer]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST campaign-suggest offer|POST /campaign-suggest/offer]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
