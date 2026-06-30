# [API] GET /point/excel/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Point Excel Adm |
| Method | `GET` |
| Path | `/point/excel/adm` |
| Current state | `active-provider` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/point|domain: point]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/point|domain: point]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET axios.excelPoint`
- API client file: `tagby-admin-front/src/views/point/point/list/storeModule.js`
- Repository method(s): `excelPoint`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/point/list/storeModule.js#excelPoint`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/point/list/storeModule.js [route-audit: live_direct via point-point-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /point/excel/adm`
  - Handler: `get_point_list_excel_adm`
  - Source: `tagby-backend/application/api/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /point/excel/adm`
  - Handler: `get_point_list_excel_adm`
  - Source: `tagby-async-2.0/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/point/point/list/storeModule.js [route-audit: live_direct via point-point-list]`

### App logic impact
- `tagby-admin-front/src/views/point/point/list/storeModule.js#excelPoint`

### Backend impact
- `tagby-backend/application/api/src/endpoint/point/__init__.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/point/__init__.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
