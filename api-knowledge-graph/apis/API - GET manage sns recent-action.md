# [API] GET /manage/sns/recent-action

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Sns Recent Action |
| Method | `GET` |
| Path | `/manage/sns/recent-action` |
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
- API client: `GET axiosFrame.getRecentAction`
- API client file: `tagby-admin-front/src/views/member/sns/list/api.js`
- Repository method(s): `getRecentAction`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/sns/list/api.js#getRecentAction`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/sns/list/api.js [route-audit: live_direct via member-sns-list]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getRecentAction`
- API client file: `tagby-admin-front/src/views/template/list/v6/api.js`
- Repository method(s): `getRecentAction`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/list/v6/api.js#getRecentAction`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/list/v6/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getRecentAction`
- API client file: `tagby-admin-front/src/views/message/dm-result/list/api.js`
- Repository method(s): `getRecentAction`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/dm-result/list/api.js#getRecentAction`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/dm-result/list/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /manage/sns/recent-action`
  - Handler: `SnsAdminViewSet.get_recent_action`
  - Source: `tagby-api-2.0/tagby_api/views/admin/sns.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/sns/list/api.js [route-audit: live_direct via member-sns-list]`
- `tagby-admin-front/src/views/message/dm-result/list/api.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/template/list/v6/api.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/member/sns/list/api.js#getRecentAction`
- `tagby-admin-front/src/views/message/dm-result/list/api.js#getRecentAction`
- `tagby-admin-front/src/views/template/list/v6/api.js#getRecentAction`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/sns.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
