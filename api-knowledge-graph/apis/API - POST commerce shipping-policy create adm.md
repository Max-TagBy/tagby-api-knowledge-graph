# [API] POST /commerce/shipping-policy/create/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Commerce Shipping Policy Create Adm |
| Method | `POST` |
| Path | `/commerce/shipping-policy/create/adm` |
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
- API client: `POST asyncV2Api.createShippingPolicy`
- API client file: `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js`
- Repository method(s): `createShippingPolicy`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#createShippingPolicy`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js [route-audit: live_direct via commerce-shipping-policy-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /commerce/shipping-policy/create/adm`
  - Handler: `create_shipping_policy_adm`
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
- `tagby-admin-front/src/views/commerce/shipping_policy/list-v2/composables/useShippingPolicyApi.js#createShippingPolicy`

### Backend impact
- `tagby-backend/application/api/src/endpoint/commerce/shipping_policy.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /delivery/create-policy`.
- App flow appears migrated or aliased: `POST /manage/commerce/shipping-policy`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST delivery create-policy|POST /delivery/create-policy]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - POST manage commerce shipping-policy|POST /manage/commerce/shipping-policy]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST delivery create-policy|POST /delivery/create-policy]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage commerce shipping-policy|POST /manage/commerce/shipping-policy]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
