# [API] GET /delivery-destination/list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Destination List |
| Method | `GET` |
| Path | `/delivery-destination/list` |
| Current state | `active-legacy` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/delivery-destination|domain: delivery-destination]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/delivery-destination|domain: delivery-destination]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `GET CommerceApi.getDeliveryList`
- API client file: `tagby-app-2.0/lib/data/network/api/commerce_api.dart`
- Repository method(s): `getDeliveryList`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getDeliveryList`
- Business logic caller(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_order/market_order_bloc.dart`
- Screen/UI candidate(s):
  - `tagby-app-2.0/lib/features/main_tab/market/screen/market_order/market_order_screen.dart#MarketOrderScreen [route-audit: app_live_entrypoint]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /delivery-destination/list`
  - Handler: `DeliveryDestinationInfoViewSet.get_delivery_destination`
  - Source: `tagby-api-2.0/tagby_api/views/delivery_destination.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_order/market_order_screen.dart#MarketOrderScreen [route-audit: app_live_entrypoint]`

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/commerce_repository.dart#getDeliveryList`
- `tagby-app-2.0/lib/features/main_tab/market/screen/market_order/market_order_bloc.dart`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/delivery_destination.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage order-group delivery-list|GET /manage/order-group/delivery-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
