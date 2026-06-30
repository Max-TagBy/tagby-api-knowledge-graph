# [API] POST /inf-adjust/apply/upload/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Inf Adjust Apply Upload Biz |
| Method | `POST` |
| Path | `/inf-adjust/apply/upload/biz` |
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
- API client: `POST fastAsyncAPI.fetchExcelGuide`
- API client file: `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Repository method(s): `fetchExcelGuide`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts#fetchExcelGuide`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /inf-adjust/apply/upload/biz`
  - Handler: `upload_excel_inf_adjust_biz`
  - Source: `tagby-backend/application/api/src/endpoint/inf_adjust/apply.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /inf-adjust/apply/upload/biz`
  - Handler: `upload_excel_inf_adjust_biz`
  - Source: `tagby-async-2.0/src/endpoint/inf_adjust/apply.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts#fetchExcelGuide`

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
| `same-app-flow` | [[apis/API - GET inf-adjust guide download biz|GET /inf-adjust/guide/download/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
