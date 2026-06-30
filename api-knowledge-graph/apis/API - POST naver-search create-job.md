# [API] POST /naver-search/create-job

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Naver Search Create Job |
| Method | `POST` |
| Path | `/naver-search/create-job` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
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
- [[domains/naver-search|domain: naver-search]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/naver-search|domain: naver-search]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST axios.registerKeywordRankingJob`
- API client file: `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts`
- Repository method(s): `registerKeywordRankingJob`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts#registerKeywordRankingJob`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- not discovered

### tagby-api-2.0
- Route: `POST /naver-search/create-job`
  - Handler: `NaverSearchViewSet.create_job`
  - Source: `tagby-api-2.0/tagby_api/views/naver_search/naver_search.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/instant/keyword-ranking/index.ts#registerKeywordRankingJob`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/views/naver_search/naver_search.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Legacy provider exists; no backend counterpart was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET naver-search result|GET /naver-search/result]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
