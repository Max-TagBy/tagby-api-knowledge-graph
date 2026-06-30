# [API] GET /commerce/shipping-policy/product/list/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Shipping Policy Product List Adm |
| Method | `GET` |
| Path | `/commerce/shipping-policy/product/list/adm` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/commerce|domain: commerce]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/commerce|domain: commerce]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET asyncV2Api.fetchShippingPolicyProductList`
- API client file: `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js`
- Repository method(s): `fetchShippingPolicyProductList`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#fetchShippingPolicyProductList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js [route-audit: live_direct via commerce-shipping-policy-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /commerce/shipping-policy/product/list/adm`
  - Handler: `get_shipping_policy_product_list_adm`
  - Source: `tagby-backend/application/api/src/endpoint/commerce/shipping_policy.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js [route-audit: live_direct via commerce-shipping-policy-list]`

### App logic impact
- `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#fetchShippingPolicyProductList`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/shipping_policy.py`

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
