# [API] PUT /commerce/shipping-policy/update/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Shipping Policy Update Adm |
| Method | `PUT` |
| Path | `/commerce/shipping-policy/update/adm` |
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
- API client: `PUT asyncV2Api.updateShippingPolicy`
- API client file: `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js`
- Repository method(s): `updateShippingPolicy`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#updateShippingPolicy`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js [route-audit: live_direct via commerce-shipping-policy-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PUT /commerce/shipping-policy/update/adm`
  - Handler: `update_shipping_policy_adm`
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
- `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#updateShippingPolicy`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/shipping_policy.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /delivery/update-policy`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST delivery update-policy|POST /delivery/update-policy]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST delivery update-policy|POST /delivery/update-policy]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
