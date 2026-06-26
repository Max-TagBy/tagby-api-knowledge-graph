---
type: api
method: "GET"
path: "/commerce/mystore/inf"
state: "active-backend"
domain: "commerce"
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
  - "domain/commerce"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] GET /commerce/mystore/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Mystore Inf |
| Method | `GET` |
| Path | `/commerce/mystore/inf` |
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
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET CommerceAsyncApi.getCommerceMystoreInf`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_async_api.dart`
- Repository method(s): `getCommerceMystoreInf`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getCommerceMystoreInf`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart#MyStoreSellingProductsHistoryScreen [route-audit: actual]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/mystore/inf`
  - Handler: `get_store_info_inf`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/store.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart#MyStoreSellingProductsHistoryScreen [route-audit: actual]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getCommerceMystoreInf`
- `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/store.py`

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
