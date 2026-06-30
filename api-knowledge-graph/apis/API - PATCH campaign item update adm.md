# [API] PATCH /campaign/item/update/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign Item Update Adm |
| Method | `PATCH` |
| Path | `/campaign/item/update/adm` |
| Current state | `active-backend` |
| Used by | `tagby-admin-front` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `live_or_referenced` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `PATCH asyncV2Api.updateItem`
- API client file: `tagby-admin-front/src/views/campaign/compt/active-detail/useInputOfferItem.js`
- Repository method(s): `updateItem`
- Repository caller(s):
  - `tagby-admin-front/src/views/campaign/compt/active-detail/useInputOfferItem.js#updateItem`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/campaign/compt/active-detail/useInputOfferItem.js [route-audit: live_depth via campaign-compt-active-detail]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PATCH /campaign/item/update/adm`
  - Handler: `update_campaign_item_adm`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/item.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/campaign/compt/active-detail/useInputOfferItem.js [route-audit: live_depth via campaign-compt-active-detail]`

### App logic impact
- `tagby-admin-front/src/views/campaign/compt/active-detail/useInputOfferItem.js#updateItem`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/item.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /manage/screenshot-job/update`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST manage screenshot-job update|POST /manage/screenshot-job/update]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST manage screenshot-job update|POST /manage/screenshot-job/update]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
