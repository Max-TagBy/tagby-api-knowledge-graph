# [API] GET /manage/posting-ranking-log/get-detail

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Manage Posting Ranking Log Get Detail |
| Method | `GET` |
| Path | `/manage/posting-ranking-log/get-detail` |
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
- API client: `GET axios.fetchDetail`
- API client file: `tagby-admin-front/src/store/tagby/postingRankingLog.js`
- Repository method(s): `fetchDetail`
- Repository caller(s):
  - `tagby-admin-front/src/store/tagby/postingRankingLog.js#fetchDetail`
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
- Route: `GET /manage/posting-ranking-log/get-detail`
  - Handler: `PostingRankingLogAdminViewSet.get_detail`
  - Source: `tagby-api-2.0/tagby_api/views/admin/posting_ranking_log.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-admin-front/src/store/tagby/postingRankingLog.js#fetchDetail`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/admin/posting_ranking_log.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `GET /instagram-dm/group/detail/adm`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET instagram-dm group detail adm|GET /instagram-dm/group/detail/adm]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET instagram-dm group detail adm|GET /instagram-dm/group/detail/adm]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST manage app-push get-detail|POST /manage/app-push/get-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget detail|GET /manage/app-widget/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage app-widget {pk}|GET /manage/app-widget/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage banner {idx}|GET /manage/banner/{idx}/]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage brand-sns {pk}|GET /manage/brand-sns/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage notice-re notice-detail|GET /manage/notice-re/notice-detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product-update {pk}|GET /manage/product-update/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET manage product {pk}|GET /manage/product/{pk}]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE manage update-content {pk}|DELETE /manage/update-content/{pk}]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
