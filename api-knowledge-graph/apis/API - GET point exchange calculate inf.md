---
type: api
method: "GET"
path: "/point/exchange/calculate/inf"
state: "active-backend"
domain: "point"
provider_status: "backend-only"
migration_status: "migrated"
cleanup_status: "not-a-cleanup-candidate"
usage_status: "used"
confidence: "confirmed"
repos:
  - "tagby-app-2.0"
  - "tagby-backend"
providers:
  - "tagby-backend"
used_by:
  - "tagby-app-2.0"
tags:
  - "api"
  - "state/active-backend"
  - "domain/point"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] GET /point/exchange/calculate/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Point Exchange Calculate Inf |
| Method | `GET` |
| Path | `/point/exchange/calculate/inf` |
| Current state | `active-backend` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/point|domain: point]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/point|domain: point]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET PointAsyncApi.getPointExchangeCalculate`
- API client file: `tagby-app-2.0/lib/data/network/api/point_async_api.dart`
- Repository method(s): `getPointExchangeCaculate`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/point_repository.dart#getPointExchangeCaculate`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_screen.dart#LessThen500Modal [route-audit: actual]`
  - `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_screen.dart#PointWithdrawScreen [route-audit: actual]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /point/exchange/calculate/inf`
  - Handler: `calculate_inf_point_exchange_amount`
  - Source: `tagby-backend/application/api/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_screen.dart#LessThen500Modal [route-audit: actual]`
- `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_screen.dart#PointWithdrawScreen [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/point_repository.dart#getPointExchangeCaculate`
- `tagby-app-2.0/lib/features/main_tab/my_page/points/withdraw/point_withdraw_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/point/__init__.py`

### Legacy impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
- [ ] Response field or type changed?
- [ ] App DTO/model parsing affected?
- [ ] Empty/error/loading state affected?
- [ ] Screen-specific behavior affected?
- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?
- [ ] Alias or renamed endpoint needs confirmation?
- Provider status: `backend-only`
- Confidence: `confirmed`
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

## Human Notes
- Purpose: TODO
- Policy: TODO
- Migration decision: TODO
- Delete decision: TODO
- History: created by api_graph_harness at 2026-06-25T08:53:35Z
