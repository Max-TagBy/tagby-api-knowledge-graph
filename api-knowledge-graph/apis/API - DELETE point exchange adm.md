# [API] DELETE /point/exchange/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Point Exchange Adm |
| Method | `DELETE` |
| Path | `/point/exchange/adm` |
| Current state | `active-provider` |
| Used by | `tagby-admin-front` |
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
- API client: `DELETE axios.cancelExchange`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js`
- Repository method(s): `cancelExchange`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#cancelExchange`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.approveExchange`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js`
- Repository method(s): `approveExchange`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#approveExchange`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `DELETE asyncV2Api.cancelExchange`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js`
- Repository method(s): `cancelExchange`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#cancelExchange`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js [route-audit: live_direct via inf-adjust-exchange-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST asyncV2Api.approveExchange`
- API client file: `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js`
- Repository method(s): `approveExchange`
- Repository caller(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#approveExchange`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js [route-audit: live_direct via inf-adjust-exchange-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `DELETE /point/exchange/adm`
  - Handler: `adm_exchange_inf_point_cancel`
  - Source: `tagby-backend/application/api/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `DELETE /point/exchange/adm`
  - Handler: `adm_exchange_inf_point_cancel`
  - Source: `tagby-async-2.0/src/endpoint/point/__init__.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js [route-audit: live_direct via inf-adjust-exchange-list]`
- `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#approveExchange`
- `tagby-admin-front/src/views/point/inf_adjust/list-v2/composables/useInfAdjustApi.js#cancelExchange`
- `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#approveExchange`
- `tagby-admin-front/src/views/point/inf_adjust/list/StoreModule.js#cancelExchange`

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
