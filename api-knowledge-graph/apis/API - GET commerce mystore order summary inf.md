# [API] GET /commerce/mystore/order/summary/inf

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Mystore Order Summary Inf |
| Method | `GET` |
| Path | `/commerce/mystore/order/summary/inf` |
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
- API client: `GET ProductAsyncApi.getProductMystoreOrderSummary`
- API client file: `tagby-app-2.0/lib/data/network/api/product_async_api.dart`
- Repository method(s): `getProductMystoreOrderSummary`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductMystoreOrderSummary`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart#MyStoreSellingProductsHistoryScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/mystore/order/summary/inf`
  - Handler: `get_myshop_order_summary_inf`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/store.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /commerce/mystore/order/summary/inf`
  - Handler: `get_myshop_order_summary_inf`
  - Source: `tagby-async-2.0/src/endpoint/commerce/store.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart#MyStoreSellingProductsHistoryScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/product_repository.dart#getProductMystoreOrderSummary`
- `tagby-app-2.0/lib/features/main_tab/my_page/my_store/my_store_selling_products_history_screen.dart`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/store.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/commerce/store.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
