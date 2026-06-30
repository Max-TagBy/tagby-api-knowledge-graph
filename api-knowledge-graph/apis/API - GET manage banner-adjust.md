# [API] GET /manage/banner-adjust

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Banner Adjust |
| Method | `GET` |
| Path | `/manage/banner-adjust` |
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
- API client: `GET axios.getAdjustList`
- API client file: `tagby-admin-front/src/views/banner-adjust/storeModule.js`
- Repository method(s): `getAdjustList`
- Repository caller(s):
  - `tagby-admin-front/src/views/banner-adjust/storeModule.js#getAdjustList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/banner-adjust/storeModule.js [route-audit: live_direct via banner-adjust]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.setAdjust`
- API client file: `tagby-admin-front/src/views/banner-adjust/storeModule.js`
- Repository method(s): `setAdjust`
- Repository caller(s):
  - `tagby-admin-front/src/views/banner-adjust/storeModule.js#setAdjust`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/banner-adjust/storeModule.js [route-audit: live_direct via banner-adjust]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `GET,POST /manage/banner-adjust`
  - Handler: `BannerAdjustInfoAdminViewset.banner_adjust`
  - Source: `tagby-api-2.0/tagby_api/views/admin/banner_adjust.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/banner-adjust/storeModule.js [route-audit: live_direct via banner-adjust]`

### App logic impact
- `tagby-admin-front/src/views/banner-adjust/storeModule.js#getAdjustList`
- `tagby-admin-front/src/views/banner-adjust/storeModule.js#setAdjust`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/banner_adjust.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
