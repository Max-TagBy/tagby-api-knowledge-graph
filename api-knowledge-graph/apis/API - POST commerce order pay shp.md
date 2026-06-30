# [API] POST /commerce/order/pay/shp

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Order Pay Shp |
| Method | `POST` |
| Path | `/commerce/order/pay/shp` |
| Current state | `active-provider` |
| Used by | `tagby-commerce-2.0` |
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
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `POST fastAxios.nicepaySubmit`
- API client file: `tagby-commerce-2.0/src/views/OrderPage.vue`
- Repository method(s): `nicepaySubmit`
- Repository caller(s):
  - `tagby-commerce-2.0/src/views/OrderPage.vue#nicepaySubmit`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/views/OrderPage.vue`
- Usage status: `used`

### tagby-commerce-2.0
- API client: `POST fastAxios.post`
- API client file: `tagby-commerce-2.0/src/views/OrderPage.vue`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-commerce-2.0/src/views/OrderPage.vue`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/views/OrderPage.vue`
- Usage status: `used`

### tagby-commerce-2.0
- API client: `POST fastAxios.requestPayment`
- API client file: `tagby-commerce-2.0/src/views/OrderProcess.vue`
- Repository method(s): `requestPayment`
- Repository caller(s):
  - `tagby-commerce-2.0/src/views/OrderProcess.vue#requestPayment`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/views/OrderProcess.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /commerce/order/pay/shp`
  - Handler: `pay_order_shp`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/order.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /commerce/order/pay/shp`
  - Handler: `pay_order_shp`
  - Source: `tagby-async-2.0/src/endpoint/commerce/order.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/views/OrderPage.vue`
- `tagby-commerce-2.0/src/views/OrderProcess.vue`

### App logic impact
- `tagby-commerce-2.0/src/views/OrderPage.vue`
- `tagby-commerce-2.0/src/views/OrderPage.vue#nicepaySubmit`
- `tagby-commerce-2.0/src/views/OrderProcess.vue#requestPayment`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/order.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/commerce/order.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
