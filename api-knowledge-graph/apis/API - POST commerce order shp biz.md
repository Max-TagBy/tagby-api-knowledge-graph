# [API] POST /commerce/order/shp/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Order Shp Biz |
| Method | `POST` |
| Path | `/commerce/order/shp/biz` |
| Current state | `active-backend` |
| Used by | `tagby-commerce-2.0` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-commerce-2.0|tagby-commerce-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-commerce-2.0|tagby-commerce-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-commerce-2.0
- API client: `POST fastAxios.nicepayStart`
- API client file: `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue`
- Repository method(s): `nicepayStart`
- Repository caller(s):
  - `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue#nicepayStart`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue`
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
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /commerce/order/shp/biz`
  - Handler: `create_shopper_order`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/order.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue`
- `tagby-commerce-2.0/src/views/OrderPage.vue`

### App logic impact
- `tagby-commerce-2.0/src/components/Example/NicepayAuthPay.vue#nicepayStart`
- `tagby-commerce-2.0/src/views/OrderPage.vue`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/order.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
