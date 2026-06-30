# [API] DELETE /report/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Report Biz |
| Method | `DELETE` |
| Path | `/report/biz` |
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
- API client: `DELETE fastAsyncAPI.fetchDeleteReport`
- API client file: `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Repository method(s): `fetchDeleteReport`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts#fetchDeleteReport`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastAsyncAPI.fetchCreateReport`
- API client file: `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Repository method(s): `fetchCreateReport`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts#fetchCreateReport`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT fastAsyncAPI.fetchDeleteReport`
- API client file: `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Repository method(s): `fetchDeleteReport`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts#fetchDeleteReport`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `DELETE /report/biz`
  - Handler: `delete_report`
  - Source: `tagby-backend/application/api/src/endpoint/report/adv.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `DELETE /report/biz`
  - Handler: `delete_report`
  - Source: `tagby-async-2.0/src/endpoint/report/adv.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts#fetchCreateReport`
- `tagby-frontend/apps/tagby/src/api/tools/campaign-stats/index.ts#fetchDeleteReport`

### Backend impact
- `tagby-backend/application/api/src/endpoint/report/adv.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/report/adv.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
