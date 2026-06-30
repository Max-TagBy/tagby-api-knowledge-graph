# [API] GET /inf-adjust/business-info/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Inf Adjust Business Info Biz |
| Method | `GET` |
| Path | `/inf-adjust/business-info/biz` |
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
- API client: `GET fastAsyncAPI.fetchBusinessInfo`
- API client file: `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Repository method(s): `fetchBusinessInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts#fetchBusinessInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `POST fastAsyncAPI.fetchBusinessInfo`
- API client file: `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Repository method(s): `fetchBusinessInfo`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts#fetchBusinessInfo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /inf-adjust/business-info/biz`
  - Handler: `get_inf_adjust_business_info_biz`
  - Source: `tagby-backend/application/api/src/endpoint/inf_adjust/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /inf-adjust/business-info/biz`
  - Handler: `get_inf_adjust_business_info_biz`
  - Source: `tagby-async-2.0/src/endpoint/inf_adjust/__init__.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/instant/adjustment/index.ts#fetchBusinessInfo`

### Backend impact
- `tagby-backend/application/api/src/endpoint/inf_adjust/__init__.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/inf_adjust/__init__.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
