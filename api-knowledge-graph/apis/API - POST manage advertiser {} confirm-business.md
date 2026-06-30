# [API] POST /manage/advertiser/{}/confirm-business/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Advertiser {} Confirm Business |
| Method | `POST` |
| Path | `/manage/advertiser/{}/confirm-business/` |
| Current state | `used` |
| Used by | `tagby-admin-front` |
| Provided by | `not discovered` |
| Provider status | `app-only` |
| Migration status | `missing-provider` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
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
- API client: `POST axios.confirmBusiness`
- API client file: `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js`
- Repository method(s): `confirmBusiness`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#confirmBusiness`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.confirmBusiness`
- API client file: `tagby-admin-front/src/store/tagby/advertiser.js`
- Repository method(s): `confirmBusiness`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/advertiser.js#confirmBusiness`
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
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `used`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`

### App logic impact
- `tagby-admin-front/src/store/tagby/advertiser.js#confirmBusiness`
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#confirmBusiness`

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
