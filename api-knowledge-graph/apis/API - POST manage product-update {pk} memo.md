# [API] POST /manage/product-update/{pk}/memo

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Product Update {Pk} Memo |
| Method | `POST` |
| Path | `/manage/product-update/{pk}/memo` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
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
- API client: `POST axios.createMemo`
- API client file: `tagby-admin-front/src/views/commerce/product_update/others-detail/storeModule.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product_update/others-detail/storeModule.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product_update/others-detail/storeModule.js [route-audit: live_depth via commerce-product-update-others-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.createMemo`
- API client file: `tagby-admin-front/src/views/commerce/product_update/update-detail/storeModule.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product_update/update-detail/storeModule.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product_update/update-detail/storeModule.js [route-audit: live_depth via commerce-product-update-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/product-update/{pk}/memo`
  - Handler: `ProductUpdateAdminViewSet.create_memo`
  - Source: `tagby-api-2.0/tagby_api/views/admin/product_update.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/commerce/product_update/others-detail/storeModule.js [route-audit: live_depth via commerce-product-update-others-detail]`
- `tagby-admin-front/src/views/commerce/product_update/update-detail/storeModule.js [route-audit: live_depth via commerce-product-update-detail]`

### App logic impact
- `tagby-admin-front/src/views/commerce/product_update/others-detail/storeModule.js#createMemo`
- `tagby-admin-front/src/views/commerce/product_update/update-detail/storeModule.js#createMemo`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/product_update.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - POST manage compt-re create-memo|POST /manage/compt-re/create-memo]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage memo create-memo|POST /manage/memo/create-memo]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage product {pk} memo|POST /manage/product/{pk}/memo]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
