# [API] GET /product_list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Product List |
| Method | `GET` |
| Path | `/product_list` |
| Current state | `active-provider` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/product_list|domain: product_list]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/product_list|domain: product_list]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET ProductAsyncApi.getProductList`
- API client file: `tagby-app-2.0/lib/data/network/api/product_async_api.dart`
- Repository method(s): `getProductList`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductList`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_list/market_list_bloc.dart`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart#BestSellingScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_list/market_list_screen.dart#MarketListScreen [route-audit: app_live_entrypoint]`
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart#MarketScreen [route-audit: app_dead_screen_candidate]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/product/list/inf`
  - Handler: `get_product_list_inf`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/product.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /commerce/product/list/inf`
  - Handler: `get_product_list_inf`
  - Source: `tagby-async-2.0/src/endpoint/commerce/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart#BestSellingScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_list/market_list_screen.dart#MarketListScreen [route-audit: app_live_entrypoint]`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart#MarketScreen [route-audit: app_dead_screen_candidate]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductList`
- `tagby-app-2.0/lib/features/main_tab/home/best/best_selling_screen.dart`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_list/market_list_bloc.dart`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/product.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/commerce/product.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
