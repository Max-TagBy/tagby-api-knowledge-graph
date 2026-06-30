# [API] GET /v2/subscription/biz/

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | V2 Subscription Biz |
| Method | `GET` |
| Path | `/v2/subscription/biz/` |
| Current state | `active-legacy` |
| Used by | `tagby-frontend` |
| Provided by | `tagby-api-2.0` |
| Provider status | `legacy-only` |
| Migration status | `not-started` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/v2|domain: v2]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-frontend|tagby-frontend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/v2|domain: v2]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-frontend|tagby-frontend]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-frontend
- API client: `GET axios.getUserSubscriptionV2`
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
- not discovered

### tagby-api-2.0
- Route: `ANY /v2/subscription/biz/`
  - Handler: `AdvertiserSubscriptionView.as_view`
  - Source: `tagby-api-2.0/tagby_api/config/urls.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-legacy`
- Cleanup candidate: `none`

### App screen impact
- `tagby-frontend/apps/tagby/src/api/account/subscription.ts`

### App logic impact
- `tagby-frontend/apps/tagby/src/api/account/subscription.ts#getUserSubscriptionV2`

### Backend impact
- not discovered

### Legacy impact
- `tagby-api-2.0/tagby_api/config/urls.py`

### Other provider impact
- not discovered

### Migration/alias signal
- App flow appears migrated or aliased: `POST /subscription/paug/biz`.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
| Relation | API | Why |
| --- | --- | --- |
| `migration-counterpart` | [[apis/API - POST subscription paug biz|POST /subscription/paug/biz]] | `migrated-via-app-wrapper` from static migration scan |
| `same-app-flow` | [[apis/API - POST subscription paug biz|POST /subscription/paug/biz]] | Same app repository method |
<!-- AUTO:RELATED_APIS_END -->
