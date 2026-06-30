# [API] GET /campaign/list/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign List Biz |
| Method | `GET` |
| Path | `/campaign/list/biz` |
| Current state | `active-mixed` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0, tagby-backend` |
| Provider status | `both` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.queryFn`
- API client file: `tagby-frontend/apps/main/pages/recruit/index.vue`
- Repository method(s): `queryFn`
- Repository caller(s):
  - `tagby-frontend/apps/main/pages/recruit/index.vue#queryFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/pages/recruit/index.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET axios.get`
- API client file: `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /campaign/list/biz`
  - Handler: `get_campaign_list_for_biz`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/list.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `GET /campaign/list/biz`
  - Handler: `CampaignViewSet.adv_campaign_list_renew`
  - Source: `tagby-api-2.0/tagby_api/views/campaign/campaign.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-mixed`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/pages/recruit/index.vue`
- `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`

### App logic impact
- `tagby-frontend/apps/main/pages/recruit/index.vue#queryFn`
- `tagby-frontend/apps/tagby/src/api/campaign/dashboard/index.ts`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/list.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/campaign/campaign.py`

### Other provider impact
- not discovered

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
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
| `same-app-flow` | [[apis/API - GET report stats comments biz|GET /report/stats/comments/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats comments share|GET /report/stats/comments/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats share|GET /report/stats/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET subscription product biz|GET /subscription/product/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
