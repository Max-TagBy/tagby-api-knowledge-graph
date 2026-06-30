# [API] GET /subscription/product/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Product Biz |
| Method | `GET` |
| Path | `/subscription/product/biz` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-async-2.0, tagby-backend` |
| Provider status | `multi-provider` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/subscription|domain: subscription]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/subscription|domain: subscription]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET fastApi.queryFn`
- API client file: `tagby-frontend/apps/main/pages/pricing.vue`
- Repository method(s): `queryFn`
- Repository caller(s):
  - `tagby-frontend/apps/main/pages/pricing.vue#queryFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/main/pages/pricing.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET authFastApi.onCloseFloatingState`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`
- Repository method(s): `onCloseFloatingState`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue#onCloseFloatingState`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET authFastApi.get`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET authFastApi.get`
- API client file: `tagby-frontend/apps/tagby/src/components/tools/campaign-stats/common/ModalUpgradeReportPlan.vue`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/tools/campaign-stats/common/ModalUpgradeReportPlan.vue`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/tools/campaign-stats/common/ModalUpgradeReportPlan.vue`
- Usage status: `used`

### tagby-frontend
- API client: `GET authFastApi.fetchPlans`
- API client file: `tagby-frontend/apps/tagby/src/store/modules/subscription-product.ts`
- Repository method(s): `fetchPlans`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/store/modules/subscription-product.ts#fetchPlans`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/store/modules/subscription-product.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /subscription/product/biz`
  - Handler: `get_regular_subs_product_biz`
  - Source: `tagby-backend/application/api/src/endpoint/subscription/product.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `GET /subscription/product/biz`
  - Handler: `get_regular_subs_product_biz`
  - Source: `tagby-async-2.0/src/endpoint/subscription/product.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/main/pages/pricing.vue`
- `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- `tagby-frontend/apps/tagby/src/components/tools/campaign-stats/common/ModalUpgradeReportPlan.vue`
- `tagby-frontend/apps/tagby/src/store/modules/subscription-product.ts`

### App logic impact
- `tagby-frontend/apps/main/pages/pricing.vue#queryFn`
- `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue#onCloseFloatingState`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- `tagby-frontend/apps/tagby/src/components/tools/campaign-stats/common/ModalUpgradeReportPlan.vue`
- `tagby-frontend/apps/tagby/src/store/modules/subscription-product.ts#fetchPlans`

### Backend impact
- `tagby-backend/application/api/src/endpoint/subscription/product.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/subscription/product.py`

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
| `same-app-flow` | [[apis/API - GET report stats comments biz|GET /report/stats/comments/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats comments share|GET /report/stats/comments/share]] | Same app repository method |
| `same-app-flow` | [[apis/API - GET report stats share|GET /report/stats/share]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
