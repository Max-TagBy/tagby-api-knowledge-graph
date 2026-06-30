# [API] POST /manage/memo/create-memo

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Memo Create Memo |
| Method | `POST` |
| Path | `/manage/memo/create-memo` |
| Current state | `active-legacy` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `mixed_needs_removal_review` |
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
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/commerce/order-group/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/order-group/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/order-group/detail/api.js [route-audit: live_depth via commerce-order-group-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/commerce/product/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/commerce/product/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/commerce/product/detail/api.js [route-audit: live_depth via commerce-product-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/member/inf/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/inf/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/inf/detail/api.js [route-audit: live_depth via member-inf-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/template/detail/v6/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v6/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v6/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/template/detail/v7/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v7/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v7/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/template/detail/v5/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v5/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v5/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST syncApi.createMemo`
- API client file: `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/web-manage/update-content-re/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/web-manage/update-content-re/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/web-manage/update-content-re/detail/api.js [route-audit: live_depth via update-content-re-create]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/campaign/screenshot-log/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/screenshot-log/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/screenshot-log/detail/api.js [route-audit: live_depth via screenshot-log-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/campaign/expg/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/expg/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/expg/detail/api.js [route-audit: live_depth via campaign-expg-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js [route-audit: url_only_candidate_dead via campaign-simple-recruit-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.createMemo`
- API client file: `tagby-admin-front/src/views/app-widget/widget-re/detail/api.js`
- Repository method(s): `createMemo`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/widget-re/detail/api.js#createMemo`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/widget-re/detail/api.js [route-audit: live_depth via app-manage-alert-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/memo/create-memo`
  - Handler: `MemoAdminViewSet.create_memo`
  - Source: `tagby-api-2.0/tagby_api/views/admin/memo.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/app-widget/widget-re/detail/api.js [route-audit: live_depth via app-manage-alert-detail]`
- `tagby-admin-front/src/views/campaign/expg/detail/api.js [route-audit: live_depth via campaign-expg-detail]`
- `tagby-admin-front/src/views/campaign/screenshot-log/detail/api.js [route-audit: live_depth via screenshot-log-detail]`
- `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js [route-audit: url_only_candidate_dead via campaign-simple-recruit-detail]`
- `tagby-admin-front/src/views/commerce/order-group/detail/api.js [route-audit: live_depth via commerce-order-group-detail]`
- `tagby-admin-front/src/views/commerce/product/detail/api.js [route-audit: live_depth via commerce-product-detail]`
- `tagby-admin-front/src/views/member/inf/detail/api.js [route-audit: live_depth via member-inf-detail]`
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`
- `tagby-admin-front/src/views/template/detail/v5/api.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/template/detail/v6/api.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/template/detail/v7/api.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/web-manage/update-content-re/detail/api.js [route-audit: live_depth via update-content-re-create]`

### App logic impact
- `tagby-admin-front/src/views/app-widget/widget-re/detail/api.js#createMemo`
- `tagby-admin-front/src/views/campaign/expg/detail/api.js#createMemo`
- `tagby-admin-front/src/views/campaign/screenshot-log/detail/api.js#createMemo`
- `tagby-admin-front/src/views/campaign/simple-recruit/detail/api.js#createMemo`
- `tagby-admin-front/src/views/commerce/order-group/detail/api.js#createMemo`
- `tagby-admin-front/src/views/commerce/product/detail/api.js#createMemo`
- `tagby-admin-front/src/views/member/inf/detail/api.js#createMemo`
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#createMemo`
- `tagby-admin-front/src/views/template/detail/v5/api.js#createMemo`
- `tagby-admin-front/src/views/template/detail/v6/api.js#createMemo`
- `tagby-admin-front/src/views/template/detail/v7/api.js#createMemo`
- `tagby-admin-front/src/views/web-manage/update-content-re/detail/api.js#createMemo`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/memo.py`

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
| `same-app-flow` | [[apis/API - POST manage product-update {pk} memo|POST /manage/product-update/{pk}/memo]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage product {pk} memo|POST /manage/product/{pk}/memo]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
