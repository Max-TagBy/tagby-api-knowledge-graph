# [API] GET /point/inf-adjust/list/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Point Inf Adjust List Inf |
| Method | `GET` |
| Path | `/point/inf-adjust/list/inf` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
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
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/point|domain: point]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET PointAsyncApi.getPointInfAdjustList`
- API client file: `tagby-app-2.0/lib/data/network/api/point_async_api.dart`
- Repository method(s): `getPointInfAdjustList`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/point_repository.dart#getPointInfAdjustList`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/points/point_history/point_histroy_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/points/point_history/point_history_screen.dart#PointHistoryScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /point/inf-adjust/list/inf`
  - Handler: `get_inf_adjustment_point_list_inf`
  - Source: `tagby-backend/application/api/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /point/inf-adjust/list/inf`
  - Handler: `get_inf_adjustment_point_list_inf`
  - Source: `tagby-async-2.0/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/points/point_history/point_history_screen.dart#PointHistoryScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/point_repository.dart#getPointInfAdjustList`
- `tagby-app-2.0/lib/features/main_tab/my_page/points/point_history/point_histroy_bloc.dart`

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
