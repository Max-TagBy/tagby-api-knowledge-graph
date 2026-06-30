# [API] GET /manage/product/vendors

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Product Vendors |
| Method | `GET` |
| Path | `/manage/product/vendors` |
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
- API client: `GET axios.fetchVendorList`
- API client file: `tagby-admin-front/src/views/commerce/product/detail/storeModule.js`
- Repository method(s): `fetchVendorList`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product/detail/storeModule.js#fetchVendorList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product/detail/storeModule.js [route-audit: live_depth via commerce-product-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.fetchVendorList`
- API client file: `tagby-admin-front/src/views/commerce/product/create/actions.js`
- Repository method(s): `fetchVendorList`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product/create/actions.js#fetchVendorList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product/create/actions.js [route-audit: live_depth via commerce-product-re-create]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchVendorList`
- API client file: `tagby-admin-front/src/store/tagby/product.js`
- Repository method(s): `fetchVendorList`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/product.js#fetchVendorList`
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
- Route: `GET /manage/product/vendors`
  - Handler: `ProductAdminViewSet.get_vendor_list`
  - Source: `tagby-api-2.0/tagby_api/views/admin/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/product/create/actions.js [route-audit: live_depth via commerce-product-re-create]`
- `tagby-admin-front/src/views/commerce/product/detail/storeModule.js [route-audit: live_depth via commerce-product-detail]`

### App logic impact
- `tagby-admin-front/src/store/tagby/product.js#fetchVendorList`
- `tagby-admin-front/src/views/commerce/product/create/actions.js#fetchVendorList`
- `tagby-admin-front/src/views/commerce/product/detail/storeModule.js#fetchVendorList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/product.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
