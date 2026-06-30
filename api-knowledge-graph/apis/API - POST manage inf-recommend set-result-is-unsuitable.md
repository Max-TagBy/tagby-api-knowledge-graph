# [API] POST /manage/inf-recommend/set-result-is-unsuitable

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Inf Recommend Set Result Is Unsuitable |
| Method | `POST` |
| Path | `/manage/inf-recommend/set-result-is-unsuitable` |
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
- API client: `POST axiosFrame.setResultIsUnsuitable`
- API client file: `tagby-admin-front/src/views/member/inf-recommend/detail/api.js`
- Repository method(s): `setResultIsUnsuitable`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/inf-recommend/detail/api.js#setResultIsUnsuitable`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/inf-recommend/detail/api.js [route-audit: live_depth via member-inf-recommend-create]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axiosFrame.setResultIsUnsuitable`
- API client file: `tagby-admin-front/src/views/member/inf-type/list/api.js`
- Repository method(s): `setResultIsUnsuitable`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/inf-type/list/api.js#setResultIsUnsuitable`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/inf-type/list/api.js [route-audit: url_only_candidate_dead via member-inf-type-list]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /manage/inf-recommend/set-result-is-unsuitable`
  - Handler: `InfRecommendAdminViewSet.set_result_is_unsuitable`
  - Source: `tagby-api-2.0/tagby_api/views/admin/inf_recommend.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/inf-recommend/detail/api.js [route-audit: live_depth via member-inf-recommend-create]`
- `tagby-admin-front/src/views/member/inf-type/list/api.js [route-audit: url_only_candidate_dead via member-inf-type-list]`

### App logic impact
- `tagby-admin-front/src/views/member/inf-recommend/detail/api.js#setResultIsUnsuitable`
- `tagby-admin-front/src/views/member/inf-type/list/api.js#setResultIsUnsuitable`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/inf_recommend.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
