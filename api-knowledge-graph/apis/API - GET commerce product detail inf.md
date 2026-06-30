# [API] GET /commerce/product/detail/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Product Detail Inf |
| Method | `GET` |
| Path | `/commerce/product/detail/inf` |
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
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET ProductAsyncApi.getProductDetail`
- API client file: `tagby-app-2.0/lib/data/network/api/product_async_api.dart`
- Repository method(s): `getProductDetail`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductDetail`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_screen.dart#MarketDetailScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/product/detail/inf`
  - Handler: `get_product_detail_inf`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/product.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /commerce/product/detail/inf`
  - Handler: `get_product_detail_inf`
  - Source: `tagby-async-2.0/src/endpoint/commerce/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_screen.dart#MarketDetailScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductDetail`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/product.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/commerce/product.py`

### Migration/alias signal
- App flow appears migrated or aliased: `GET /product/detail/vendor`.
- App flow appears migrated or aliased: `GET /product/v2/detail/vendor`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET product detail vendor|GET /product/detail/vendor]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET product v2 detail vendor|GET /product/v2/detail/vendor]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET product detail vendor|GET /product/detail/vendor]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET product v2 detail vendor|GET /product/v2/detail/vendor]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
