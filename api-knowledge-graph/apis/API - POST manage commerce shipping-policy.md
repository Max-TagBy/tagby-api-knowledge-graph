# [API] POST /manage/commerce/shipping-policy

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Commerce Shipping Policy |
| Method | `POST` |
| Path | `/manage/commerce/shipping-policy` |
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
- API client: `POST axios.createShippingPolicy`
- API client file: `tagby-admin-front/src/views/commerce/components/product/ShippingPolicyModal.vue`
- Repository method(s): `createShippingPolicy`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/components/product/ShippingPolicyModal.vue#createShippingPolicy`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/components/product/ShippingPolicyModal.vue [route-audit: unknown_route via not-mapped]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/commerce/shipping-policy`
  - Handler: `CommerceAdminViewset.add_product_to_package`
  - Source: `tagby-api-2.0/tagby_api/views/admin/commerce.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/components/product/ShippingPolicyModal.vue [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/commerce/components/product/ShippingPolicyModal.vue#createShippingPolicy`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/commerce.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /commerce/shipping-policy/create/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST commerce shipping-policy create adm|POST /commerce/shipping-policy/create/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST commerce shipping-policy create adm|POST /commerce/shipping-policy/create/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST delivery create-policy|POST /delivery/create-policy]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
