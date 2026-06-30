# [API] POST /subscription/plans/preview/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Plans Preview Biz |
| Method | `POST` |
| Path | `/subscription/plans/preview/biz` |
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
- [[domains/subscription|domain: subscription]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/subscription|domain: subscription]] | Endpoint first path segment |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST authFastApi.fetchPreview`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/subscription/pause/ModalPauseSubscription.vue`
- Repository method(s): `fetchPreview`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/pause/ModalPauseSubscription.vue#fetchPreview`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/pause/ModalPauseSubscription.vue`
- Usage status: `used`

### tagby-frontend
- API client: `POST authFastApi.post`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/subscription/refund/ModalRefundInfo.vue`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/refund/ModalRefundInfo.vue`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/refund/ModalRefundInfo.vue`
- Usage status: `used`

### tagby-frontend
- API client: `POST authFastApi.handlePlanSelect`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- Repository method(s): `handlePlanSelect`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue#handlePlanSelect`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /subscription/plans/preview/biz`
  - Handler: `plan_pricing_preview`
  - Source: `tagby-backend/application/api/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- not discovered
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-backend`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/pause/ModalPauseSubscription.vue`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/refund/ModalRefundInfo.vue`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/pause/ModalPauseSubscription.vue#fetchPreview`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/refund/ModalRefundInfo.vue`
- `tagby-frontend/apps/tagby/src/components/mypage/subscription/subscribe/ModalSubscribe.vue#handlePlanSelect`

### Backend impact
- `tagby-backend/application/api/src/endpoint/subscription/manage.py`

### Legacy impact
- not discovered

### Other provider impact
- not discovered

### Migration/alias signal
- Backend provider exists; no exact legacy provider was matched.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
