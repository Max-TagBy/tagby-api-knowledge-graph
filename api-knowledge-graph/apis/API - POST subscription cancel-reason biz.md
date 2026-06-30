# [API] POST /subscription/cancel-reason/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Cancel Reason Biz |
| Method | `POST` |
| Path | `/subscription/cancel-reason/biz` |
| Current state | `active-provider` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0, tagby-async-2.0, tagby-backend` |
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
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-async-2.0|tagby-async-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/subscription|domain: subscription]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-async-2.0|tagby-async-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `POST authFastApi.onSuccess`
- API client file: `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`
- Repository method(s): `onSuccess`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue#onSuccess`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /subscription/cancel-reason/biz`
  - Handler: `create_regular_subs_cancel_reason_biz`
  - Source: `tagby-backend/application/api/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `ANY /subscription/cancel-reason/biz/`
  - Handler: `cancel_reason_adv`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `POST /subscription/cancel-reason/biz`
  - Handler: `create_regular_subs_cancel_reason_biz`
  - Source: `tagby-async-2.0/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue`

### App logic impact
- `tagby-frontend/apps/tagby/src/components/mypage/SubscriptionPage.vue#onSuccess`

### Backend impact
- `tagby-backend/application/api/src/endpoint/subscription/manage.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/subscription/manage.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
