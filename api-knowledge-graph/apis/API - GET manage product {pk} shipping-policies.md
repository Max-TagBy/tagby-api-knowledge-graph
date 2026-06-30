# [API] GET /manage/product/{pk}/shipping-policies

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Product {Pk} Shipping Policies |
| Method | `GET` |
| Path | `/manage/product/{pk}/shipping-policies` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/manage|domain: manage]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/manage|domain: manage]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET axios.fetchShippingPolicyList`
- API client file: `tagby-admin-front/src/views/commerce/product/detail/storeModule.js`
- Repository method(s): `fetchShippingPolicyList`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product/detail/storeModule.js#fetchShippingPolicyList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product/detail/storeModule.js [route-audit: live_depth via commerce-product-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchShippingPolicyList`
- API client file: `tagby-admin-front/src/store/tagby/product.js`
- Repository method(s): `fetchShippingPolicyList`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/product.js#fetchShippingPolicyList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /manage/product/{pk}/shipping-policies`
  - Handler: `ProductAdminViewSet.get_shipping_policies`
  - Source: `tagby-api-2.0/tagby_api/views/admin/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/product/detail/storeModule.js [route-audit: live_depth via commerce-product-detail]`

### App logic impact
- `tagby-admin-front/src/store/tagby/product.js#fetchShippingPolicyList`
- `tagby-admin-front/src/views/commerce/product/detail/storeModule.js#fetchShippingPolicyList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/product.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /commerce/shipping-policy/list/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET commerce shipping-policy list adm|GET /commerce/shipping-policy/list/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET commerce shipping-policy list adm|GET /commerce/shipping-policy/list/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-re shipping-policy-list|GET /manage/product-re/shipping-policy-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
