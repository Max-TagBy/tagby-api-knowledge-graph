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
| Provided by | `tagby-api-2.0, tagby-backend` |
| Provider status | `both` |
| Migration status | `mapped` |
| Cleanup status | `not-a-cleanup-candidate` |
| Client removal review | `unknown_entrypoint` |
| Confidence | `confirmed` |
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
### Edges
- [[domains/influencer|domain: influencer]]
- [[repos/tagby-api-2.0|tagby-api-2.0]]
- [[repos/tagby-app-2.0|tagby-app-2.0]]
- [[repos/tagby-backend|tagby-backend]]

### Details
| Type | Node | Why |
| --- | --- | --- |
| `domain` | [[domains/influencer|domain: influencer]] | Endpoint first path segment |
| `repo` | [[repos/tagby-api-2.0|tagby-api-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-app-2.0|tagby-app-2.0]] | API is used or provided by this repo |
| `repo` | [[repos/tagby-backend|tagby-backend]] | API is used or provided by this repo |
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

### Other provider impact
- not discovered

### Migration/alias signal
- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
- No active API relationship discovered.
<!-- AUTO:RELATED_APIS_END -->
