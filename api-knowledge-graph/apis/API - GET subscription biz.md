# [API] GET /subscription/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Biz |
| Method | `GET` |
| Path | `/subscription/biz` |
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
- API client: `GET fastApi.get`
- API client file: `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT fastApi.put`
- API client file: `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Repository method(s): `not discovered`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT fastApi.sendUpgradeEventToGTM`
- API client file: `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Repository method(s): `sendUpgradeEventToGTM`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts#sendUpgradeEventToGTM`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `GET /subscription/biz`
  - Handler: `get_subs_biz`
  - Source: `tagby-backend/application/api/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `GET /subscription/biz`
  - Handler: `SubscriptionInfoViewSet.subscription_adv`
  - Source: `tagby-api-2.0/tagby_api/views/subscription/subscription.py`
  - Confidence: `confirmed`

### tagby-async-2.0
- Route: `GET /subscription/biz`
  - Handler: `get_subs_biz`
  - Source: `tagby-async-2.0/src/endpoint/subscription/manage.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-provider`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/subscription.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/subscription.ts`
- `tagby-frontend/apps/tagby/src/api/subscription.ts#sendUpgradeEventToGTM`

### Backend impact
- `tagby-backend/application/api/src/endpoint/subscription/manage.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/subscription/subscription.py`

### Other provider impact
- `tagby-async-2.0/src/endpoint/subscription/manage.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
