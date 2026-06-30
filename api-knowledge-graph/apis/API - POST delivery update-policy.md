# [API] POST /delivery/update-policy

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Update Policy |
| Method | `POST` |
| Path | `/delivery/update-policy` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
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
- [[domains/delivery|domain: delivery]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/delivery|domain: delivery]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.updateShippingPolicy`
- API client file: `tagby-frontend/apps/tagby/src/components/Vendor/Product/BundledShippingModal.vue`
- Repository method(s): `updateShippingPolicy`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/BundledShippingModal.vue#updateShippingPolicy`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/BundledShippingModal.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /delivery/update-policy`
  - Handler: `DeliveryInfoViewset.update_shipping_policy`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/delivery.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/BundledShippingModal.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/BundledShippingModal.vue#updateShippingPolicy`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/delivery.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `PUT /commerce/shipping-policy/update/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - PUT commerce shipping-policy update adm|PUT /commerce/shipping-policy/update/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - PUT commerce shipping-policy update adm|PUT /commerce/shipping-policy/update/adm]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
