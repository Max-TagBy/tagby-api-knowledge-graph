# [API] GET /notice/list/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Notice List Biz |
| Method | `GET` |
| Path | `/notice/list/biz` |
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
- [[domains/notice|domain: notice]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/notice|domain: notice]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET tagbyAPI.fetchNoticeList`
- API client file: `tagby-frontend/apps/main/api/notice/index.ts`
- Repository method(s): `fetchNoticeList`
- Repository caller(s):
  - `tagby-frontend/apps/main/api/notice/index.ts#fetchNoticeList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/api/notice/index.ts`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.requestNoticeList`
- API client file: `tagby-frontend/apps/tagby/src/views/CustomerCenter.vue`
- Repository method(s): `requestNoticeList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/CustomerCenter.vue#requestNoticeList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/CustomerCenter.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.requestNoticeList`
- API client file: `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`
- Repository method(s): `requestNoticeList`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue#requestNoticeList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /notice/list/biz`
  - Handler: `NoticeInfoViewSet.list_adv_notice`
  - Source: `tagby-api-2.0/tagby_api/views/notice/notice.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/api/notice/index.ts`
- `tagby-frontend/apps/tagby/src/views/CustomerCenter.vue`
- `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue`

### App logic impact
- `tagby-frontend/apps/main/api/notice/index.ts#fetchNoticeList`
- `tagby-frontend/apps/tagby/src/views/CustomerCenter.vue#requestNoticeList`
- `tagby-frontend/apps/tagby/src/views/Vendor/VendorLogin.vue#requestNoticeList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/notice/notice.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
