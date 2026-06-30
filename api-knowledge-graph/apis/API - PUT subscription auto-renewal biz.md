# [API] PUT /subscription/auto-renewal/biz

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Subscription Auto Renewal Biz |
| Method | `PUT` |
| Path | `/subscription/auto-renewal/biz` |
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
- API client: `PUT fastApi.pauseSubscription`
- API client file: `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Repository method(s): `pauseSubscription`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts#pauseSubscription`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Usage status: `used`

### tagby-frontend
- API client: `PUT fastApi.resumeSubscription`
- API client file: `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Repository method(s): `resumeSubscription`
- Repository caller(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts#resumeSubscription`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - `tagby-frontend/apps/tagby/src/api/subscription.ts`
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `PUT /subscription/auto-renewal/biz`
  - Handler: `update_subscription_auto_renewal_biz`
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
- `tagby-frontend/apps/tagby/src/api/subscription.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/subscription.ts#pauseSubscription`
- `tagby-frontend/apps/tagby/src/api/subscription.ts#resumeSubscription`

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
