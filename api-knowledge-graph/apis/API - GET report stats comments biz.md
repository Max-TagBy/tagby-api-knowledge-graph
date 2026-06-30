# [API] GET /report/stats/comments/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Report Stats Comments Biz |
| Method | `GET` |
| Path | `/report/stats/comments/biz` |
| Current state | `active-backend` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-backend` |
| Provider status | `backend-only` |
| Migration status | `migrated` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/report|domain: report]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/report|domain: report]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.queryFn`
- API client file: `tagby-frontend/apps/tagby/src/views/tools/campaign-stats/report/preview.vue`
- Repository method(s): `queryFn`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/views/tools/campaign-stats/report/preview.vue#queryFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/views/tools/campaign-stats/report/preview.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /report/stats/comments/biz`
  - Handler: `get_report_sns_entry_comment_list_biz`
  - Source: `tagby-backend/application/api/src/endpoint/report/adv.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/views/tools/campaign-stats/report/preview.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/views/tools/campaign-stats/report/preview.vue#queryFn`

### Backend impact
- `tagby-backend/application/api/src/endpoint/report/adv.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `same-app-flow` | [[apis/API - GET agent session detail|GET /agent/session/detail]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET auth login social list biz|GET /auth/login/social/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET auth session list biz|GET /auth/session/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET block list biz|GET /block/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET campaign filter biz|GET /campaign/filter/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET campaign list biz|GET /campaign/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET inf-rec job detail biz|GET /inf-rec/job/detail/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET inf-rec job list biz|GET /inf-rec/job/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET inf-rec job result list biz|GET /inf-rec/job/result/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm account biz|GET /instagram-dm/account/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm bookmark-group list|GET /instagram-dm/bookmark-group/list]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm group biz|GET /instagram-dm/group/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm group list biz|GET /instagram-dm/group/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm target list biz|GET /instagram-dm/target/list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET instagram-dm target simple-list biz|GET /instagram-dm/target/simple-list/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report detail share|GET /report/detail/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats biz|GET /report/stats/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats comments share|GET /report/stats/comments/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats share|GET /report/stats/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET subscription product biz|GET /subscription/product/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
