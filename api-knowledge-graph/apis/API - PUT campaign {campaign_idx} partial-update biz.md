# [API] PUT /campaign/{campaign_idx}/partial-update/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Campaign {Campaign Idx} Partial Update Biz |
| Method | `PUT` |
| Path | `/campaign/{campaign_idx}/partial-update/biz` |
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
- [[domains/campaign|domain: campaign]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/campaign|domain: campaign]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `PUT fastApi.mutationFn`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/progress/ProgressFormFooter.vue`
- Repository method(s): `mutationFn`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/progress/ProgressFormFooter.vue#mutationFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/progress/ProgressFormFooter.vue`
- Usage status: `used`

### tagby-frontend
- API client: `PUT fastApi.mutationFn`
- API client file: `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormFooter.vue`
- Repository method(s): `mutationFn`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormFooter.vue#mutationFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormFooter.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PUT /campaign/{campaign_idx}/partial-update/biz`
  - Handler: `update_campaign_after_registration`
  - Source: `tagby-backend/application/api/src/endpoint/campaign/biz.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/progress/ProgressFormFooter.vue`
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormFooter.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/progress/ProgressFormFooter.vue#mutationFn`
- `tagby-frontend/apps/tagby/src/components/Campaign/create/purchase-review/recruiting/RecruitingFormFooter.vue#mutationFn`

### Backend impact
- `tagby-backend/application/api/src/endpoint/campaign/biz.py`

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
| `same-app-flow` | [[apis/API - POST auth login add-social biz|POST /auth/login/add-social/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST block create biz|POST /block/create/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE block delete biz|DELETE /block/delete/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign-item v2 update biz|PUT /campaign-item/v2/update/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign-mission {mission_idx} biz|PUT /campaign-mission/{mission_idx}/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST campaign-reward biz|POST /campaign-reward/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign-reward {cash_reward_idx} biz|PUT /campaign-reward/{cash_reward_idx}/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST campaign biz|POST /campaign/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST campaign copy biz|POST /campaign/copy/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign update-selected-at biz|PUT /campaign/update-selected-at/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST campaign v2 {campaign_idx} register biz|POST /campaign/v2/{campaign_idx}/register/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT campaign {campaign_idx} biz|PUT /campaign/{campaign_idx}/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST crema review-hook register|POST /crema/review-hook/register]] | Same app repository method |
| `same-app-flow` | [[apis/API - PUT crema review-hook update|PUT /crema/review-hook/update]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST inf-rec job biz|POST /inf-rec/job/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm account save biz|POST /instagram-dm/account/save/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm group activate biz|POST /instagram-dm/group/activate/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm group create biz|POST /instagram-dm/group/create/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm group deactivate biz|POST /instagram-dm/group/deactivate/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE instagram-dm group delete biz|DELETE /instagram-dm/group/delete/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm target bulk-create biz|POST /instagram-dm/target/bulk-create/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - DELETE instagram-dm target delete biz|DELETE /instagram-dm/target/delete/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST instagram-dm target load-bookmark biz|POST /instagram-dm/target/load-bookmark/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST report stats refresh biz|POST /report/stats/refresh/biz]] | Same app repository method |
| `same-app-flow` | [[apis/API - POST subscription re-pay biz|POST /subscription/re-pay/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
