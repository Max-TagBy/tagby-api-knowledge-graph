# [API] GET /instagram-dm/group/detail/adm

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Instagram Dm Group Detail Adm |
| Method | `GET` |
| Path | `/instagram-dm/group/detail/adm` |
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
- [[domains/instagram-dm|domain: instagram-dm]]
- [[repos/tagby-admin-front|tagby-admin-front]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/instagram-dm|domain: instagram-dm]] | Endpoint first path segment |
| `repo` | [[repos/tagby-admin-front|tagby-admin-front]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-admin-front
- API client: `GET asyncV2Api.fetchDetail`
- API client file: `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js`
- Repository method(s): `fetchDetail`
- Repository caller(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#fetchDetail`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /instagram-dm/group/detail/adm`
  - Handler: `get_dm_group_detail`
  - Source: `tagby-backend/application/api/src/endpoint/instagram_dm/group.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js [route-audit: live_depth via message-dm-group-create]`

### App logic impact
- `tagby-admin-front/src/views/message/dm-group/detail-v2/composables/useDmGroupDetailApi.js#fetchDetail`

### Backend impact
- `tagby-backend/application/api/src/endpoint/instagram_dm/group.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /manage/app-push/get-detail`.
- App flow appears migrated or aliased: `GET /manage/app-widget/detail`.
- App flow appears migrated or aliased: `GET /manage/app-widget/{pk}`.
- App flow appears migrated or aliased: `GET /manage/brand-sns/{pk}`.
- App flow appears migrated or aliased: `GET /manage/notice-re/notice-detail`.
- App flow appears migrated or aliased: `GET /manage/posting-ranking-log/get-detail`.
- App flow appears migrated or aliased: `GET /manage/product-update/{pk}`.
- App flow appears migrated or aliased: `GET /manage/product/{pk}`.
- App flow appears migrated or aliased: `DELETE /manage/update-content/{pk}`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage app-widget detail|GET /manage/app-widget/detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage app-widget {pk}|GET /manage/app-widget/{pk}]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage brand-sns {pk}|GET /manage/brand-sns/{pk}]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage notice-re notice-detail|GET /manage/notice-re/notice-detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage posting-ranking-log get-detail|GET /manage/posting-ranking-log/get-detail]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage product-update {pk}|GET /manage/product-update/{pk}]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - GET manage product {pk}|GET /manage/product/{pk}]] | `migrated-via-app-wrapper` from static migration scan |
| `migration-counterpart` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget detail|GET /manage/app-widget/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget {pk}|GET /manage/app-widget/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage banner {idx}|GET /manage/banner/{idx}/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage brand-sns {pk}|GET /manage/brand-sns/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage notice-re notice-detail|GET /manage/notice-re/notice-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage posting-ranking-log get-detail|GET /manage/posting-ranking-log/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-update {pk}|GET /manage/product-update/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product {pk}|GET /manage/product/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
