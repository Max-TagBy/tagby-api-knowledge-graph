# [API] GET /product/v2/detail/vendor

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Product V2 Detail Vendor |
| Method | `GET` |
| Path | `/product/v2/detail/vendor` |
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
- [[domains/product|domain: product]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/product|domain: product]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET axios.getProductDetail`
- API client file: `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`
- Repository method(s): `getProductDetail`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#getProductDetail`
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
- Route: `GET /product/v2/detail/vendor`
  - Handler: `ProductInfoViewset.get_product_detail_by_vendor_v2`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#getProductDetail`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/product.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /commerce/product/detail/inf`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET commerce product detail inf|GET /commerce/product/detail/inf]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET commerce product detail inf|GET /commerce/product/detail/inf]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET product detail vendor|GET /product/detail/vendor]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
