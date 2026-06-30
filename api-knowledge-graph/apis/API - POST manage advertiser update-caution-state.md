# [API] POST /manage/advertiser/update-caution-state

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Advertiser Update Caution State |
| Method | `POST` |
| Path | `/manage/advertiser/update-caution-state` |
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
- API client: `POST axios.advUpdateCautionState`
- API client file: `tagby-admin-front/src/views/member/userStoreModule.js`
- Repository method(s): `advUpdateCautionState`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/userStoreModule.js#advUpdateCautionState`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/userStoreModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.updateCautionState`
- API client file: `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js`
- Repository method(s): `updateCautionState`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#updateCautionState`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.advUpdateCautionState`
- API client file: `tagby-admin-front/src/views/member/advertiser/list/storeModule.js`
- Repository method(s): `advUpdateCautionState`
- Repository caller(s):
  - `tagby-admin-front/src/views/member/advertiser/list/storeModule.js#advUpdateCautionState`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/member/advertiser/list/storeModule.js [route-audit: unknown_route via not-mapped]`
- Usage status: `used`

### tagby-admin-front
- API client: `POST axios.updateCautionState`
- API client file: `tagby-admin-front/src/store/tagby/advertiser.js`
- Repository method(s): `updateCautionState`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/advertiser.js#updateCautionState`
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
- Route: `POST /manage/advertiser/update-caution-state`
  - Handler: `AdvertiserAdminViewSet.update_adv_caution_state`
  - Source: `tagby-api-2.0/tagby_api/views/admin/advertiser.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js [route-audit: live_depth via member-adv-view]`
- `tagby-admin-front/src/views/member/advertiser/list/storeModule.js [route-audit: unknown_route via not-mapped]`
- `tagby-admin-front/src/views/member/userStoreModule.js [route-audit: unknown_route via not-mapped]`

### App logic impact
- `tagby-admin-front/src/store/tagby/advertiser.js#updateCautionState`
- `tagby-admin-front/src/views/member/advertiser/detail/storeModule.js#updateCautionState`
- `tagby-admin-front/src/views/member/advertiser/list/storeModule.js#advUpdateCautionState`
- `tagby-admin-front/src/views/member/userStoreModule.js#advUpdateCautionState`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/advertiser.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
