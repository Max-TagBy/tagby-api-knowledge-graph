# [API] PATCH /product/state

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Product State |
| Method | `PATCH` |
| Path | `/product/state` |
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
- API client: `PATCH axios.requestDelete`
- API client file: `tagby-frontend/apps/tagby/src/api/vendor/product/index.ts`
- Repository method(s): `requestDelete`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/vendor/product/index.ts#requestDelete`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/vendor/product/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT axios.changeState`
- API client file: `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`
- Repository method(s): `changeState`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#changeState`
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
- Route: `PATCH,PUT /product/state`
  - Handler: `ProductInfoViewset.update_product_state`
  - Source: `tagby-api-2.0/tagby_api/views/commerce/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/vendor/product/index.ts`
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/vendor/product/index.ts#requestDelete`
- `tagby-frontend/apps/tagby/src/components/Vendor/Product/ProductMethods.ts#changeState`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/commerce/product.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - PATCH product option-stocks|PATCH /product/option-stocks]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST product request-delete|POST /product/request-delete]] | Same app repository method |
| `same-app-flow` | [[apis/API - PATCH product stock|PATCH /product/stock]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
