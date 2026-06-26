---
type: api
method: "POST"
path: "/influencer/device-token/update"
state: "active-mixed"
domain: "influencer"
provider_status: "both"
migration_status: "mapped"
cleanup_status: "not-a-cleanup-candidate"
usage_status: "used"
confidence: "confirmed"
repos:
  - "tagby-app-2.0"
  - "tagby-backend"
  - "tagby-api-2.0"
providers:
  - "tagby-backend"
  - "tagby-api-2.0"
used_by:
  - "tagby-app-2.0"
tags:
  - "api"
  - "state/active-mixed"
  - "domain/influencer"
  - "repo/tagby-app-2-0"
  - "repo/tagby-backend"
  - "repo/tagby-api-2-0"
generated_by: "api_graph_harness"
generated_at: "2026-06-26T02:53:36Z"
---
# [API] POST /influencer/device-token/update

## Summary
<!-- AUTO:SUMMARY_START -->
| Field | Value |
| --- | --- |
| Name | Influencer Device Token Update |
| Method | `POST` |
| Path | `/influencer/device-token/update` |
| Current state | `active-mixed` |
| Used by | `tagby-app-2.0` |
| Provided by | `tagby-backend, tagby-api-2.0` |
| Provider status | `both` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
### tagby-app-2.0
- API client: `POST InfluencerAsyncApi.postFcmTokenUpdate`
- API client file: `tagby-app-2.0/lib/data/network/api/influencer_async_api.dart`
- Repository method(s): `postFcmTokenUpdate`
- Repository caller(s):
  - `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#postFcmTokenUpdate`
- Business logic caller(s):
  - not discovered
- Screen/UI candidate(s):
  - not discovered
- Usage status: `used`
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
### tagby-backend
- Route: `POST /influencer/device-token/update`
  - Handler: `update`
  - Source: `tagby-backend/application/api/src/endpoint/user/influencer/device_token.py`
  - Confidence: `confirmed`

### tagby-api-2.0
- Route: `POST /influencer/device-token/update`
  - Handler: `InfluencerInfoViewSet.update_device_token`
  - Source: `tagby-api-2.0/tagby_api/views/influencer.py`
  - Confidence: `confirmed`
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
- Current state: `active-mixed`
- Cleanup candidate: `none`

### App screen impact
- not discovered

### App logic impact
- `tagby-app-2.0/lib/data/repository/remote/impl/influencer_repository.dart#postFcmTokenUpdate`

### Backend impact
- `tagby-backend/application/api/src/endpoint/user/influencer/device_token.py`

### Legacy impact
- `tagby-api-2.0/tagby_api/views/influencer.py`

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
- [ ] Response field or type changed?
- [ ] App DTO/model parsing affected?
- [ ] Empty/error/loading state affected?
- [ ] Screen-specific behavior affected?
- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?
- [ ] Alias or renamed endpoint needs confirmation?
- Provider status: `both`
- Confidence: `confirmed`
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

## Human Notes
- Purpose: TODO
- Policy: TODO
- Migration decision: TODO
- Delete decision: TODO
- History: created by api_graph_harness at 2026-06-25T08:53:35Z
