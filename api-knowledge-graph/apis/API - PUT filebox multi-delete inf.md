# [API] PUT /filebox/multi-delete/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Filebox Multi Delete Inf |
| Method | `PUT` |
| Path | `/filebox/multi-delete/inf` |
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
- [[domains/filebox|domain: filebox]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/filebox|domain: filebox]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PUT tagbyApiHandler.getFiles`
- API client file: `tagby-frontend/apps/tagby/src/api/file-box/index.ts`
- Repository method(s): `getFiles`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/file-box/index.ts#getFiles`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/file-box/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PUT /filebox/multi-delete/inf`
  - Handler: `delete_filebox_multiple`
  - Source: `tagby-backend/application/api/src/endpoint/filebox.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/file-box/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/file-box/index.ts#getFiles`

### Backend impact
- `tagby-backend/application/api/src/endpoint/filebox.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /pre-posting/submit`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST pre-posting submit|POST /pre-posting/submit]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET file list INF {}|GET /file/list/INF/{}/]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST pre-posting submit|POST /pre-posting/submit]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
