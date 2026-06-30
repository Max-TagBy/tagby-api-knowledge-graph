# [API] GET /manage/inf-re/campaign-list

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Inf Re Campaign List |
| Method | `GET` |
| Path | `/manage/inf-re/campaign-list` |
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
- API client: `GET axiosFrame.getCampaignList`
- API client file: `tagby-admin-front/src/views/member/inf/detail/api.js`
- Repository method(s): `getCampaignList`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/inf/detail/api.js#getCampaignList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/inf/detail/api.js [route-audit: live_depth via member-inf-detail]`
- Usage status: `used`

### tagby-admin-front
- API client: `GET axiosFrame.getCampaignList`
- API client file: `tagby-admin-front/src/views/template/detail/v5/api.js`
- Repository method(s): `getCampaignList`
- Repository caller(s):
  - `tagby-admin-front/src/views/template/detail/v5/api.js#getCampaignList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/template/detail/v5/api.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET /manage/inf-re/campaign-list`
  - Handler: `InfReAdminViewSet.get_campaign_list`
  - Source: `tagby-api-2.0/tagby_api/views/admin/inf_re.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/inf/detail/api.js [route-audit: live_depth via member-inf-detail]`
- `tagby-admin-front/src/views/template/detail/v5/api.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/views/member/inf/detail/api.js#getCampaignList`
- `tagby-admin-front/src/views/template/detail/v5/api.js#getCampaignList`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/inf_re.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /campaign/summary/biz`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET campaign summary biz|GET /campaign/summary/biz]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET campaign summary biz|GET /campaign/summary/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
