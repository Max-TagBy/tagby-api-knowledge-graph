# [API] POST /commerce/cart/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Cart Inf |
| Method | `POST` |
| Path | `/commerce/cart/inf` |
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
- API client: `POST CommerceAsyncApi.postCommerceCartInf`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_async_api.dart`
- Repository method(s): `postCommerceCartInf`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#postCommerceCartInf`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_screen.dart#MarketDetailScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-app-2.0
- API client: `GET CommerceAsyncApi.getCommerceCartInf`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_async_api.dart`
- Repository method(s): `getCommerceCartInf`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getCommerceCartInf`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_screen.dart#MarketCartScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`

### tagby-app-2.0
- API client: `DELETE CommerceAsyncApi.deleteCommerceCartInf`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_async_api.dart`
- Repository method(s): `deleteCommerceCartInf`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#deleteCommerceCartInf`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_screen.dart#MarketCartScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /commerce/cart/inf`
  - Handler: `add_cart_inf`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/cart.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /commerce/cart/inf`
  - Handler: `add_cart_inf`
  - Source: `tagby-async-2.0/src/endpoint/commerce/cart.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_screen.dart#MarketCartScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_screen.dart#MarketDetailScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#deleteCommerceCartInf`
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getCommerceCartInf`
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#postCommerceCartInf`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_cart/market_cart_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_detail/market_detail_bloc.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/cart.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/commerce/cart.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
