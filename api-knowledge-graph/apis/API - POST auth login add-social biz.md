# [API] POST /auth/login/add-social/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Auth Login Add Social Biz |
| Method | `POST` |
| Path | `/auth/login/add-social/biz` |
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
- [[domains/auth|domain: auth]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/auth|domain: auth]] | Endpoint first path segment |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST fastApi.mutationFn`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/Account/SocialLogin.vue`
- Repository method(s): `mutationFn`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Account/SocialLogin.vue#mutationFn`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/Account/SocialLogin.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /auth/login/add-social/biz`
  - Handler: `adv_add_social_login`
  - Source: `tagby-backend/application/api/src/endpoint/auth/login.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered

### tagby-async-2.0
- Route: `POST /auth/login/add-social/biz`
  - Handler: `adv_add_social_login`
  - Source: `tagby-async-2.0/src/endpoint/auth/login.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/mypage/Account/SocialLogin.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/mypage/Account/SocialLogin.vue#mutationFn`

### Backend impact
- `tagby-backend/application/api/src/endpoint/auth/login.py`

### Legacy impact
- not discovered

### Other provider impact
- `tagby-async-2.0/src/endpoint/auth/login.py`

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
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
| `same-app-flow` | [[apis/API - PUT campaign {campaign_idx} partial-update biz|PUT /campaign/{campaign_idx}/partial-update/biz]] | Same app repository method |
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
