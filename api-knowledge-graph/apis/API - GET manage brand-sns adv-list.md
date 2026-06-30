# [API] GET /manage/brand-sns/adv-list/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Brand Sns Adv List |
| Method | `GET` |
| Path | `/manage/brand-sns/adv-list/` |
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
- API client: `GET axios.fetchAdvList`
- API client file: `tagby-admin-front/src/views/brand-sns/create/storeModule.js`
- Repository method(s): `fetchAdvList`
- Repository caller(s):
  - `tagby-admin-front/src/views/brand-sns/create/storeModule.js#fetchAdvList`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/brand-sns/create/storeModule.js [route-audit: live_depth via brand-sns-create]`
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
- `tagby-admin-front/src/views/brand-sns/create/storeModule.js [route-audit: live_depth via brand-sns-create]`

### App logic impact
- `tagby-admin-front/src/views/brand-sns/create/storeModule.js#fetchAdvList`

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
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET manage compt-re adv-list|GET /manage/compt-re/adv-list]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
