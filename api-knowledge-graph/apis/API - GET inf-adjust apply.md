# [API] GET /inf-adjust/apply/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Inf Adjust Apply |
| Method | `GET` |
| Path | `/inf-adjust/apply/` |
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
- [[domains/inf-adjust|domain: inf-adjust]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/inf-adjust|domain: inf-adjust]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET adjustmentAPI.fetchAdjustApplyDetail`
- API client file: `tagby-frontend/apps/link/apis/adjustment/index.ts`
- Repository method(s): `fetchAdjustApplyDetail`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/adjustment/index.ts#fetchAdjustApplyDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/adjustment/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST adjustmentAPI.post`
- API client file: `tagby-frontend/apps/link/apis/adjustment/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/link/apis/adjustment/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/link/apis/adjustment/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /inf-adjust/apply/`
  - Handler: `get_inf_adjust_apply_detail`
  - Source: `tagby-backend/application/api/src/endpoint/inf_adjust/apply.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /inf-adjust/apply/`
  - Handler: `get_inf_adjust_apply_detail`
  - Source: `tagby-async-2.0/src/endpoint/inf_adjust/apply.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/link/apis/adjustment/index.ts`

### App logic impact
- `tagby-frontend/apps/link/apis/adjustment/index.ts`
- `tagby-frontend/apps/link/apis/adjustment/index.ts#fetchAdjustApplyDetail`

### Backend impact
- `tagby-backend/application/api/src/endpoint/inf_adjust/apply.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/inf_adjust/apply.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST inf-adjust apply bank|POST /inf-adjust/apply/bank]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST inf-adjust auth business|POST /inf-adjust/auth/business]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST inf-adjust auth name|POST /inf-adjust/auth/name]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
