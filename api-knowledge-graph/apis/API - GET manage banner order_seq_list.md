# [API] GET /manage/banner/order_seq_list/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Banner Order Seq List |
| Method | `GET` |
| Path | `/manage/banner/order_seq_list/` |
| Current state | `used` |
| Used by | `tagby-admin-front` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `likely` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/manage|domain: manage]]
- [[repos/tagby-admin-front|tagby-admin-front]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/manage|domain: manage]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET axios.fetchOrderSeqList`
- API client file: `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js`
- Repository method(s): `fetchOrderSeqList`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js#fetchOrderSeqList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js [route-audit: live_depth via app-widget-banner-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axios.fetchOrderSeqList`
- API client file: `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js`
- Repository method(s): `fetchOrderSeqList`
- Repository caller(s):
  - `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js#fetchOrderSeqList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js [route-audit: live_depth via app-widget-banner-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js [route-audit: live_depth via app-widget-banner-create]`
- `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js [route-audit: live_depth via app-widget-banner-detail]`

### App logic impact
- `tagby-admin-front/src/views/app-widget/banner/create/storeModule.js#fetchOrderSeqList`
- `tagby-admin-front/src/views/app-widget/banner/detail/storeModule.js#fetchOrderSeqList`

### Backend impact
- not discovered

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- No migration or alias signal discovered.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
