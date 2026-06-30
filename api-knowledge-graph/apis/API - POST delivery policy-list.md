# [API] POST /delivery/policy-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Delivery Policy List |
| Method | `POST` |
| Path | `/delivery/policy-list` |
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
- API client: `POST axios.getShippingPolicy`
- API client file: `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`
- Repository method(s): `getShippingPolicy`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#getShippingPolicy`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /delivery/policy-list`
  - Handler: `DeliveryInfoViewset.get_shipping_policy_list`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/delivery.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#getShippingPolicy`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/delivery.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage commerce shipping-policy-list|GET /manage/commerce/shipping-policy-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
