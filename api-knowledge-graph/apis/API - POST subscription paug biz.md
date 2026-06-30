# [API] POST /subscription/paug/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Paug Biz |
| Method | `POST` |
| Path | `/subscription/paug/biz` |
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
- API client: `POST axios.getUserSubscriptionV2`
- API client file: `tagby-frontend/apps/tagby/src/api/account/subscription.ts`
- Repository method(s): `getUserSubscriptionV2`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/account/subscription.ts#getUserSubscriptionV2`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/account/subscription.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /subscription/paug/biz`
  - Handler: `create_paug_subs_biz`
  - Source: `tagby-backend/application/api/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `ANY /subscription/paug/biz/`
  - Handler: `AdvertiserPAUGSubscriptionView.as_view`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `POST /subscription/paug/biz`
  - Handler: `create_paug_subs_biz`
  - Source: `tagby-async-2.0/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/account/subscription.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/account/subscription.ts#getUserSubscriptionV2`

### Backend impact
- `tagby-backend/application/api/src/endpoint/subscription/manage.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/subscription/manage.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
- App flow appears migrated or aliased: `GET /v2/subscription/biz/`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - GET v2 subscription biz|GET /v2/subscription/biz/]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - GET v2 subscription biz|GET /v2/subscription/biz/]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
